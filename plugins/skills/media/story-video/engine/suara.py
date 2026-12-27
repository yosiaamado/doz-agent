"""Voices for every line: made once, cached, measured. Their length sets the scene's length."""
import concurrent.futures
import hashlib
import json
import os

import numpy as np
import soundfile as sf
from scipy.signal import butter, resample_poly, sosfilt

from engine import layanan
from engine.efek import SR
from engine.layanan import SuaraGagal
from engine.layanan.emosi import EMOSI
from engine.naskah import FPS, bersuara

VERSI = 1  # raise when _rapikan changes, so cached clips are remade
KERAS = .11  # loudness every clip is brought to (RMS of its spoken parts)


def _setelan(d, ad, b, kit, paksa):
    """Which service speaks this line, and with what settings."""
    umum = d.get("suara") or {}
    khusus = (umum.get("tokoh") or {}).get(b["siapa"]) or {}
    nama = paksa or khusus.get("layanan") or umum.get("layanan") or "piper"
    dasar = kit.ambil("karakter", b["siapa"]).SUARA
    varian = next((it.get("varian") for it in ad["isi"] if it.get("karakter") == b["siapa"]), None)
    s = {**dasar.get(nama, {}), **dasar.get("varian", {}).get(varian, {}).get(nama, {})}
    s.update({k: v for k, v in khusus.items() if k != "layanan"})
    return nama, s


def rencana(d, kit, folder, paksa=None):
    """Every spoken line with its service and cache path."""
    hasil = []
    for ad in d["adegan"]:
        for b in ad["naskah"]:
            if not bersuara(b):
                continue
            nama, s = _setelan(d, ad, b, kit, paksa)
            lyn, teks = layanan.ambil(nama), str(b.get("ucap") or b["kata"])
            ctx = dict(folder=folder, adegan=ad["id"], baris=b["id"])
            kunci = [VERSI, nama, teks, b["emosi"], lyn.sidik(s, EMOSI[b["emosi"]])]
            if hasattr(lyn, "sidik_berkas"):
                kunci.append([ctx["adegan"], ctx["baris"], lyn.sidik_berkas(ctx)])
            h = hashlib.sha256(json.dumps(kunci, sort_keys=True).encode()).hexdigest()[:16]
            hasil.append(dict(ctx, layanan=nama, suara=s, emosi=b["emosi"], teks=teks, siapa=b["siapa"],
                              berkas=os.path.join(folder, "suara", f"{ad['id']}-{b['id']}-{h}.wav")))
    return hasil


def _rapikan(mentah, tujuan, gain_db):
    """Mono, 44.1 kHz, silence trimmed, even loudness."""
    x, sr = sf.read(mentah, dtype="float32", always_2d=True)
    x = x.mean(axis=1)
    if not len(x) or abs(x).max() < 1e-4:
        raise SuaraGagal("the service returned silence")
    ada = np.where(abs(x) > .02 * abs(x).max())[0]
    x = x[ada[0]:ada[-1] + int(.02 * sr)]
    if sr != SR:
        g = np.gcd(sr, SR)
        x = resample_poly(x, SR // g, sr // g)
    x = sosfilt(butter(2, 80, "high", fs=SR, output="sos"), x)
    bicara = x[abs(x) > .05 * abs(x).max()]
    x = x * KERAS / np.sqrt(np.mean(bicara ** 2)) * 10 ** (gain_db / 20)
    x = np.tanh(x / .95) * .95
    halus = int(.005 * SR)
    x[:halus] *= np.linspace(0, 1, halus)
    x[-halus:] *= np.linspace(1, 0, halus)
    sf.write(tujuan, x, SR)


def buat(d, kit, folder, paksa=None, izin_bayar=False, catat=print):
    """Makes missing clips. Returns {scene id: {line id: (path, seconds, loudness per frame)}}."""
    semua = rencana(d, kit, folder, paksa)
    kurang = [r for r in semua if not os.path.exists(r["berkas"])]
    os.makedirs(os.path.join(folder, "suara"), exist_ok=True)
    for nama in sorted({r["layanan"] for r in semua}):
        lyn = layanan.ambil(nama)
        catat(f"[suara] {nama}: {lyn.CATATAN}")
        huruf = sum(len(r["teks"]) for r in kurang if r["layanan"] == nama)
        if huruf and lyn.BAYAR and not izin_bayar:
            raise SuaraGagal(f"{nama} is a paid service: {huruf} characters to voice. Get the user's yes for this "
                             "amount first, then rerun with --setuju-bayar")
        if huruf and lyn.KUNCI and not os.environ.get(lyn.KUNCI):
            raise SuaraGagal(f"{nama} needs its API key in the environment variable {lyn.KUNCI}")

    def satu(r):
        mentah = r["berkas"][:-4] + ".mentah.wav"
        try:
            layanan.ambil(r["layanan"]).buat(r["teks"], r["suara"], EMOSI[r["emosi"]], mentah, r)
            _rapikan(mentah, r["berkas"], EMOSI[r["emosi"]]["keras"] if r["layanan"] != "rekaman" else 0)
        except SuaraGagal as e:
            return f"{r['adegan']}.{r['baris']}: {e}"
        finally:
            if os.path.exists(mentah):
                os.remove(mentah)

    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        gagal = [g for g in ex.map(satu, kurang) if g]
    if gagal:
        raise SuaraGagal("\n".join(gagal))
    catat(f"[suara] {len(kurang)} made, {len(semua) - len(kurang)} from cache")
    hasil = {ad["id"]: {} for ad in d["adegan"]}
    for r in semua:
        x, _ = sf.read(r["berkas"], dtype="float32")
        hasil[r["adegan"]][r["baris"]] = (r["berkas"], len(x) / SR, _mulut(x))
    return hasil


def _mulut(x):
    """Mouth opening per video frame, from the loudness of the voice."""
    n = SR // FPS
    r = [float(np.sqrt(np.mean(x[i:i + n] ** 2))) for i in range(0, len(x), n)]
    puncak = np.percentile(r, 90) or 1
    return [round(min(1., v / puncak), 2) if v > .12 * puncak else 0. for v in r]
