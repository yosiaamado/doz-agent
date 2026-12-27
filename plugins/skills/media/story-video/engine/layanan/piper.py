"""Piper: free, offline, one Indonesian voice. A stand-in narrator, not a cast.

Runs as a separate program (piper-tts is GPL-3.0). Characters differ only by pitch and speed.
"""
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from scipy.signal import resample

from engine.kit import RUMAH
from engine.layanan import SuaraGagal

BAYAR, KUNCI = False, None
CATATAN = ("piper has one Indonesian voice and no emotion control: characters are the same voice at another pitch "
           "and speed, and `emosi` only nudges speed, pitch and loudness. This voice was trained on "
           "CC BY-NC-SA 4.0 (non-commercial) recordings: replace it before a video earns money.")
MODEL = os.path.join(RUMAH, "model", "id_ID-news_tts-medium.onnx")


def _setelan(suara, emosi):
    return dict(nada=suara.get("nada", 0) + emosi["nada"], tempo=suara.get("tempo", 1.) * emosi["tempo"])


def sidik(suara, emosi):
    return {**_setelan(suara, emosi), "model": os.path.basename(MODEL)}


def buat(teks, suara, emosi, tujuan, ctx):
    if not os.path.exists(MODEL):
        raise SuaraGagal(f"voice model missing: {MODEL}. Run `cerita.py siapkan --pasang` (67 MB)")
    s = _setelan(suara, emosi)
    laju = 2 ** (s["nada"] / 12)  # speak slower by this much, then play faster: pitch moves, length stays
    h = subprocess.run([sys.executable, "-m", "piper", "-m", MODEL, "-f", tujuan, "--length-scale", f"{laju / s['tempo']:.4f}",
                        "--noise-scale", "0.6", "--noise-w-scale", "0.75"], input=teks, text=True, encoding="utf-8",
                       capture_output=True)
    if h.returncode or not os.path.exists(tujuan):
        raise SuaraGagal(f"piper failed: {h.stderr.strip()[-400:]}")
    if abs(laju - 1) > 1e-3:
        x, sr = sf.read(tujuan, dtype="float32")
        sf.write(tujuan, np.clip(resample(x, int(len(x) / laju)), -1, 1), sr)
