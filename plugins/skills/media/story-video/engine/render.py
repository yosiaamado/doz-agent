"""Stills, scene clips and the finished file. Unchanged scenes are not rendered again."""
import hashlib
import multiprocessing
import os
import subprocess

import cv2
import numpy as np
import soundfile as sf

from engine.kamera import Bingkai
from engine.kit import Kit
from engine.naskah import FPS, jadwal_adegan, taksir
from engine.panggung import Panggung, tabrakan


def susun(d, suara=None):
    """[(scene, timing, start in seconds)]. Without voices, line lengths are estimates."""
    hasil, bingkai = [], 0
    for ad in d["adegan"]:
        s = (suara or {}).get(ad["id"], {})
        lama = {b["id"]: s[b["id"]][1] if b["id"] in s else taksir(b) for b in ad["naskah"]}
        j = jadwal_adegan(ad, lama)
        hasil.append((ad, j, bingkai / FPS))
        bingkai += j["n"]
    return hasil


def _mulut(suara, id_):
    return {k: v[2] for k, v in (suara or {}).get(id_, {}).items()}


def _titik_contoh(ad, j):
    """The moments worth looking at: the middle of every line, and just before the end."""
    t = {round(min(j["durasi"] - .05, a + lama * .6), 2) for a, lama in j["garis"].values()}
    return sorted(t | {round(j["durasi"] * .97, 2)} | (set() if t else {round(j["durasi"] * .4, 2)}))


def label(a, s):
    """Scene and second in the corner of a still."""
    (w, h), _ = cv2.getTextSize(s, cv2.FONT_HERSHEY_SIMPLEX, .6, 1)
    cv2.rectangle(a, (0, 0), (w + 14, h + 14), (0, 0, 0), -1)
    cv2.putText(a, s, (7, h + 7), cv2.FONT_HERSHEY_SIMPLEX, .6, (255, 255, 255), 1, cv2.LINE_AA)


def _contoh(tugas):
    ad, j, format_, folder_video, mulut, tujuan, waktu = tugas
    b = Bingkai(format_)
    p = Panggung(ad, j, b, Kit(folder_video), mulut)
    gambar, masalah = [], {}
    for t in waktu or _titik_contoh(ad, j):
        a = p.bingkai(min(j["n"] - 1, int(t * FPS)))[..., :3].copy()
        a = cv2.resize(a, (960, 540) if format_ == "16:9" else (450, 800), interpolation=cv2.INTER_AREA)
        label(a, f"{ad['id']} {t:.2f}s")
        gambar.append(a)
    for n in range(0, j["n"], 6):  # overlaps are checked five times a second, not only in the stills
        p.bingkai(n)
        for m in tabrakan(p.kotak, b.W, b.H):
            masalah.setdefault(m, []).append(n / FPS)
    kolom = 2 if format_ == "16:9" else 4
    while len(gambar) % kolom:
        gambar.append(np.zeros_like(gambar[0]))
    cv2.imwrite(tujuan, np.vstack([np.hstack(gambar[i:i + kolom]) for i in range(0, len(gambar), kolom)]),
                [cv2.IMWRITE_JPEG_QUALITY, 88])
    return tujuan, [f"{ad['id']} {min(v):.1f}-{max(v):.1f}s: {k}" for k, v in masalah.items()]


def contoh(d, jadwal, suara, folder_video, keluar, pilih=None, waktu=None):
    os.makedirs(keluar, exist_ok=True)
    tugas = [(ad, j, d["format"], folder_video, _mulut(suara, ad["id"]), os.path.join(keluar, f"{ad['id']}.jpg"), waktu)
             for ad, j, _ in jadwal if not pilih or ad["id"] in pilih]
    return _paralel(_contoh, tugas)


def gambar(ad, j, format_, folder_video, tujuan, t):
    """One full-size picture of a scene at second `t`. Returns what overlaps."""
    b = Bingkai(format_)
    p = Panggung(ad, j, b, Kit(folder_video))
    if not cv2.imwrite(tujuan, p.bingkai(max(0, min(j["n"] - 1, int(t * FPS))))[..., :3]):
        raise RuntimeError(f"cannot write {tujuan}")
    return tabrakan(p.kotak, b.W, b.H)


def _klip(tugas):
    cv2.setNumThreads(1)
    ad, j, format_, folder_video, mulut, tujuan, _ = tugas
    b = Bingkai(format_)
    p = Panggung(ad, j, b, Kit(folder_video), mulut)
    sementara = tujuan[:-4] + ".tmp.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{b.W}x{b.H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                           "-threads", "1", "-pix_fmt", "yuv420p", sementara], stdin=subprocess.PIPE)
    for n in range(j["n"]):
        ff.stdin.write(p.bingkai(n).tobytes())
    ff.stdin.close()
    if ff.wait():
        raise RuntimeError(f"ffmpeg failed on scene {ad['id']}")
    os.replace(sementara, tujuan)
    return ad["id"]


def klip(d, jadwal, suara, folder_video, keluar, pilih=None, paksa=False, catat=print):
    """Renders the scenes that changed. Returns every clip in order."""
    os.makedirs(keluar, exist_ok=True)
    sidik_kit, tugas, urut = Kit(folder_video).sidik(), [], []
    for ad, j, _ in jadwal:
        m = _mulut(suara, ad["id"])
        gambar = {k: v for k, v in ad.items() if k not in ("efek_suara", "musik", "catatan", "tegak")}
        h = hashlib.sha256(repr((sidik_kit, d["format"], gambar, j, m)).encode()).hexdigest()[:12]
        tujuan = os.path.join(keluar, f"{ad['id']}-{h}.mp4")
        urut.append(tujuan)
        if not os.path.exists(tujuan) or (paksa and (not pilih or ad["id"] in pilih)):
            if pilih and ad["id"] not in pilih:
                continue
            tugas.append((ad, j, d["format"], folder_video, m, tujuan, None))
    for id_ in _paralel(_klip, sorted(tugas, key=lambda x: -x[1]["n"])):
        catat(f"[render] {id_}")
    catat(f"[render] {len(tugas)} scenes rendered, {len(urut) - len(tugas)} unchanged or skipped")
    return urut


def _paralel(fn, tugas):
    if len(tugas) < 2:
        return [fn(t) for t in tugas]
    # spawn, not fork: cairo and OpenCV do not survive a fork reliably, and Windows has no fork.
    with multiprocessing.get_context("spawn").Pool(min(len(tugas), os.cpu_count() or 2)) as p:
        return p.map(fn, tugas, chunksize=1)


def _sambung_suara(wav, video, tujuan):
    """The sound of `video` right behind `wav`. It was levelled when it was rendered, so it is not levelled again."""
    x, sr = sf.read(wav, always_2d=True)
    mentah = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-ac", str(x.shape[1]), "-ar", str(sr), "-f", "f32le", "-"],
                            capture_output=True, check=True).stdout
    y = np.frombuffer(mentah, "<f4").reshape(-1, x.shape[1])
    sf.write(tujuan, np.concatenate([x, y]), sr)


def gabung(klip_, suara_wav, tujuan, penutup=None):
    """Joins the scenes and the sound. `penutup`: a finished video that is put behind them as it is."""
    if penutup:
        sambung = suara_wav + ".penutup.wav"
        _sambung_suara(suara_wav, penutup, sambung)
        gabung(klip_ + [penutup], sambung, tujuan)
        return os.remove(sambung)
    daftar = tujuan + ".txt"
    with open(daftar, "w", encoding="utf-8") as f:
        f.writelines("file '{}'\n".format(os.path.abspath(k).replace("'", "'\\''")) for k in klip_)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", daftar, "-i", suara_wav, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tujuan], check=True)
    os.remove(daftar)


def bersihkan(folder, dipakai):
    """Deletes clips of earlier versions of the scenes."""
    for f in os.listdir(folder):
        if f.endswith(".mp4") and os.path.join(folder, f) not in dipakai:
            os.remove(os.path.join(folder, f))
