"""Measures the finished mp4 against its scene file. Reports; never repairs."""
import datetime
import difflib
import hashlib
import json
import os
import re
import subprocess

import cv2
import numpy as np
import soundfile as sf
from scipy.signal import correlate, resample_poly

from engine.efek import SR
from engine.kamera import Bingkai
from engine.kit import RUMAH, Kit
from engine.naskah import FPS
from engine.panggung import Panggung, tabrakan
from engine.render import _mulut, _paralel, label

WHISPER = os.path.join(RUMAH, "model", "whisper-small")
TAK_TERPERIKSA = [
    "whether the intonation sounds natural or carries the emotion: nobody has listened",
    "whether music and effects suit the mood",
    "whether viewers will keep watching",
]
ANGKA = "nol satu dua tiga empat lima enam tujuh delapan sembilan".split()


def terbilang(n):
    """12 -> 'dua belas'"""
    if n < 10:
        return ANGKA[n]
    if n < 20:
        return {10: "sepuluh", 11: "sebelas"}.get(n) or ANGKA[n - 10] + " belas"
    for besar, nama, satu in ((10 ** 9, "miliar", None), (10 ** 6, "juta", None), (1000, "ribu", "seribu"),
                              (100, "ratus", "seratus"), (10, "puluh", None)):
        if n >= besar:
            depan = satu if satu and n // besar == 1 else f"{terbilang(n // besar)} {nama}"
            return depan + (f" {terbilang(n % besar)}" if n % besar else "")


def polos(s):
    """Lower case, no punctuation, numbers in words: what two texts share when they sound alike."""
    s = re.sub(r"(?<=\d)\.(?=\d{3})", "", s.lower())
    s = re.sub(r"rp\s*([\d]+)", r"\1 rupiah", s)
    s = re.sub(r"\d+", lambda m: f" {terbilang(int(m[0]))} " if len(m[0]) < 13 else m[0], s)
    return " ".join(re.sub(r"[^\w\s]", " ", s).split())


def mirip(a, b):
    return difflib.SequenceMatcher(None, polos(a).replace(" ", ""), polos(b).replace(" ", ""), autojunk=False).ratio()


def _ff(*a):
    return subprocess.run(["ffmpeg", "-hide_banner", *a], capture_output=True, text=True, errors="replace").stderr


def _panjang(video):
    return float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of",
                                 "csv=p=0", video], capture_output=True, text=True, check=True).stdout)


def _teknis(video, jadwal, d, penutup=None):
    lapor, ukur = [], {}
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", video],
                                  capture_output=True, text=True, check=True).stdout)["streams"]
    v = next((s for s in j if s["codec_type"] == "video"), None)
    a = next((s for s in j if s["codec_type"] == "audio"), None)
    if not v or not a:
        return [("video", "the file has no picture or no sound track")], ukur
    b, harap = Bingkai(d["format"]), jadwal[-1][2] + jadwal[-1][1]["durasi"] + (_panjang(penutup) if penutup else 0)
    ukur.update(ukuran=f"{v['width']}x{v['height']}", fps=v["r_frame_rate"], durasi_gambar=round(float(v["duration"]), 2),
                durasi_suara=round(float(a["duration"]), 2), durasi_naskah=round(harap, 2))
    if (v["width"], v["height"]) != (b.W, b.H) or v["r_frame_rate"] != f"{FPS}/1":
        lapor.append(("video", f"{ukur['ukuran']} at {ukur['fps']} fps, expected {b.W}x{b.H} at {FPS}/1"))
    for k in ("durasi_gambar", "durasi_suara"):
        if abs(ukur[k] - harap) > .15:
            lapor.append(("video", f"{k} is {ukur[k]} s, the scene file gives {harap:.2f} s"))
    log = _ff("-i", video, "-vf", "blackdetect=d=1.2:pix_th=0.06,freezedetect=n=-65dB:d=2.5", "-af",
              "silencedetect=n=-50dB:d=2,ebur128=peak=true", "-f", "null", "-")
    for kata, cari in (("black picture", r"black_start:([\d.]+)"), ("picture frozen", r"freeze_start: ([\d.]+)"),
                       ("silence", r"silence_start: ([\d.]+)")):
        for t in re.findall(cari, log):
            lapor.append((_adegan_di(jadwal, float(t)), f"{kata} from {float(t):.1f} s"))
    ekor = log[log.rfind("Summary:"):]
    ukur["lufs"] = float(re.search(r"I:\s+(-?[\d.]+|-inf)", ekor)[1])
    ukur["puncak_dbfs"] = float(re.search(r"Peak:\s+(-?[\d.]+|-inf)", ekor)[1])
    if abs(ukur["lufs"] + 14) > 1:
        lapor.append(("video", f"loudness {ukur['lufs']} LUFS, expected -14"))
    if ukur["puncak_dbfs"] > -.5:
        lapor.append(("video", f"peak {ukur['puncak_dbfs']} dBFS will clip on phones"))
    return lapor, ukur


def _adegan_di(jadwal, t):
    return next((ad["id"] for ad, j, s in reversed(jadwal) if t >= s - .02), jadwal[0][0]["id"])


def cari_suara(campur, klip, at, geser=.6):
    """(seconds late, similarity 0-1) of a voice clip inside the finished sound."""
    i = int((at - geser) * SR)
    x = np.pad(campur, (max(0, -i), len(klip) + int(2 * geser * SR)))[max(0, i):][:len(klip) + int(2 * geser * SR)]
    k = correlate(x, klip, mode="valid", method="fft")
    daya = np.concatenate([[0], np.cumsum(x ** 2)])
    daya = np.sqrt(np.maximum(daya[len(klip):] - daya[:-len(klip)], 1e-9))[:len(k)]
    r = k / (daya * np.sqrt(np.sum(klip ** 2)) + 1e-9)
    p = int(np.argmax(r))
    return p / SR - geser, float(r[p])


def _suara(video, d, jadwal, bunyi, transkrip):
    """Every line: is it there, on time, clear of the music, and does it say what was written?"""
    mentah = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                            capture_output=True, check=True).stdout
    campur, lapor, baris = np.frombuffer(mentah, "<f4").astype(float), [], []
    dengar = _pendengar() if transkrip else None
    for ad, j, s in jadwal:
        for b in ad["naskah"]:
            if b["id"] not in bunyi.get(ad["id"], {}):
                continue
            klip, at = sf.read(bunyi[ad["id"]][b["id"]][0])[0], s + j["garis"][b["id"]][0]
            telat, sama = cari_suara(campur, klip, at)
            r = dict(adegan=ad["id"], baris=b["id"], siapa=b["siapa"], mulai=round(at, 2), telat=round(telat, 3),
                     jelas=round(sama, 2), naskah=str(b.get("ucap") or b["kata"]))
            baris.append(r)
            if sama < .3:
                lapor.append((ad["id"], f"{b['id']}: the voice is missing"))
                continue
            if abs(telat) > .08:
                lapor.append((ad["id"], f"{b['id']}: voice is {telat:+.2f} s off the picture"))
            if sama < .7:
                lapor.append((ad["id"], f"{b['id']}: music or effects drown the voice (clarity {sama:.2f}, wants 0.70)"))
            if dengar:
                potong = campur[max(0, int((at - .1) * SR)):int((at + .2) * SR) + len(klip)]
                r["terdengar"] = dengar(potong)
                r["cocok"] = round(mirip(r["naskah"], r["terdengar"]), 2)
                if r["cocok"] < .8:
                    r["terdengar_tanpa_musik"] = dengar(klip)
                    bersih = mirip(r["naskah"], r["terdengar_tanpa_musik"])
                    if bersih < .8:
                        lapor.append((ad["id"], f"{b['id']}: written \"{r['naskah']}\", heard \"{r['terdengar_tanpa_musik']}\""))
                    else:
                        lapor.append((ad["id"], f"{b['id']}: clear alone but not in the mix, heard \"{r['terdengar']}\""))
    return lapor, baris


def _pendengar():
    """Whisper small, offline. Returns a function: samples at SR -> text."""
    import sherpa_onnx
    f = {k: os.path.join(WHISPER, f"small-{k}{'.txt' if k == 'tokens' else '.int8.onnx'}") for k in ("encoder", "decoder", "tokens")}
    r = sherpa_onnx.OfflineRecognizer.from_whisper(**f, language="id", task="transcribe", num_threads=os.cpu_count() or 2)

    def dengar(x):
        s = r.create_stream()
        s.accept_waveform(16000, resample_poly(x, 160, 441).astype("float32"))
        r.decode_stream(s)
        return s.result.text.strip()
    return dengar


def _gambar_adegan(tugas):
    """Overlaps five times a second, and the frames the mp4 should contain."""
    cv2.setNumThreads(1)
    ad, j, format_, folder, mulut, titik = tugas
    b = Bingkai(format_)
    p, masalah, harap = Panggung(ad, j, b, Kit(folder), mulut), {}, {}
    for n in sorted(set(range(0, j["n"], 6)) | set(titik)):
        a = p.bingkai(n)
        for m in tabrakan(p.kotak, b.W, b.H):
            masalah.setdefault(m, []).append(n / FPS)
        if n in titik:
            harap[n] = cv2.resize(a[..., :3], (320, 320 * b.H // b.W), interpolation=cv2.INTER_AREA)
    return {k: (min(v), max(v)) for k, v in masalah.items()}, harap


def _gambar(video, d, jadwal, bunyi, folder, keluar):
    lapor, tugas, ambil = [], [], {}
    for k, (ad, j, s) in enumerate(jadwal):
        n = j["n"]
        titik = sorted({min(n - 1, 3), n // 2, max(0, n - 4)})
        tugas.append((ad, j, d["format"], folder, _mulut(bunyi, ad["id"]), titik))
        lihat = np.linspace(min(n - 1, 8), max(0, n - 12), max(2, min(8, round(j["durasi"] / 1.4)))).astype(int)
        for m in set(titik) | set(map(int, lihat)):
            ambil[round(s * FPS) + m] = (k, m, m in titik, m in lihat)
    hasil, v, i, lembar = _paralel(_gambar_adegan, tugas), cv2.VideoCapture(video), 0, {}
    beda = {}
    while v.grab():
        if i in ambil:
            k, m, banding, lihat = ambil[i]
            a = v.retrieve()[1]
            if banding:
                h = hasil[k][1][m]
                kecil = cv2.resize(a, (h.shape[1], h.shape[0]), interpolation=cv2.INTER_AREA)
                beda.setdefault(k, []).append(cv2.PSNR(kecil, h))
            if lihat:
                a = cv2.resize(a, (960, 540) if d["format"] == "16:9" else (450, 800), interpolation=cv2.INTER_AREA)
                label(a, f"{jadwal[k][0]['id']} {m / FPS:.1f}s")
                lembar.setdefault(k, []).append(a)
        i += 1
    os.makedirs(keluar, exist_ok=True)
    for f in os.listdir(keluar):
        if f.endswith(".jpg"):
            os.remove(os.path.join(keluar, f))
    kolom, berkas = 2 if d["format"] == "16:9" else 4, []
    for k, (ad, _, _) in enumerate(jadwal):
        for m, (a, z) in hasil[k][0].items():
            lapor.append((ad["id"], f"{a:.1f}-{z:.1f} s: {m}"))
        if min(beda.get(k, [0])) < 26:
            lapor.append((ad["id"], "the mp4 does not show what the scene file says now: render it again"))
        g = lembar.get(k, [])
        if g:
            g += [np.zeros_like(g[0])] * (-len(g) % kolom)
            p = os.path.join(keluar, f"{k + 1:02d}-{ad['id']}.jpg")
            cv2.imwrite(p, np.vstack([np.hstack(g[x:x + kolom]) for x in range(0, len(g), kolom)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
            berkas.append(p)
    return lapor, berkas


def _catatan(d, kit):
    """Not faults: things a person has to judge."""
    tokoh, klaim = {}, []
    for ad in d["adegan"]:
        for it in ad["isi"]:
            if it.get("karakter"):
                tokoh.setdefault(it["karakter"], {}).setdefault(str(it.get("varian") or next(iter(kit.ambil("karakter", it["karakter"]).VARIAN), "-")), []).append(ad["id"])
        for b in ad["naskah"]:
            if re.search(r"\d|\b(ribu|juta|miliar|triliun|persen|tahun|abad|pertama|paling|ter(besar|banyak|tua|muda|cepat|tinggi|kaya|mahal|kecil))\b", b["kata"].lower()):
                klaim.append(f"{ad['id']}.{b['id']}: {b['kata']}")
        klaim += [f"{ad['id']}.{it['id']}: {it['teks']}" for it in ad["isi"] if re.search(r"\d", str(it.get("teks", "")))]
    return dict(ganti_varian={k: v for k, v in tokoh.items() if len(v) > 1}, periksa_fakta=klaim)


def periksa(video, d, jadwal, bunyi, folder, transkrip=True, penutup=None):
    """Runs every check. Returns (report, where it was written)."""
    cap = d["format"].replace(":", "x")
    keluar = os.path.join(folder, "qc", cap)
    teknis, ukur = _teknis(video, jadwal, d, penutup)
    gambar, lembar = _gambar(video, d, jadwal, bunyi, folder, keluar)
    suara, baris = _suara(video, d, jadwal, bunyi, transkrip) if "lufs" in ukur else ([], [])
    with open(video, "rb") as f:
        sidik = hashlib.file_digest(f, "sha256").hexdigest()[:16]
    lapor = dict(video=video, sidik=sidik, waktu=datetime.datetime.now().isoformat(timespec="seconds"), ukuran=ukur,
                 masalah=[dict(jenis=jn, adegan=a, apa=p) for jn, x in (("teknis", teknis), ("gambar", gambar), ("suara", suara)) for a, p in x],
                 baris=baris, lembar=lembar, **_catatan(d, Kit(folder)),
                 tidak_diperiksa=TAK_TERPERIKSA + ([] if transkrip else ["the transcript: speech recognition was skipped"]))
    p = os.path.join(keluar, "qc.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(lapor, f, ensure_ascii=False, indent=1)
    return lapor, p
