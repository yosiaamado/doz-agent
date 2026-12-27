"""Mixes voices, music and effects into one stereo track that matches the picture."""
import json
import os
import re
import subprocess

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

from engine import musik
from engine.efek import EFEK, SR
from engine.waktu import detik

LUFS, PUNCAK = -14, -1.5  # what YouTube, Shorts and Reels play at


def _musik(d, total, bagian, folder):
    m = d.get("musik") or {}
    if m is False or m.get("gaya") == "tanpa":
        return np.zeros(int(total * SR))
    if m.get("berkas"):
        p = os.path.join(folder, m["berkas"])
        mentah = subprocess.run(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", p, "-t", str(total), "-ac", "1", "-ar", str(SR),
                                 "-f", "f32le", "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(mentah, "<f4").astype(float)
        x = np.pad(x, (0, max(0, int(total * SR) - len(x))))[:int(total * SR)]
        g = np.interp(np.arange(len(x)) / SR, [a for a, _ in bagian],
                      [{"normal": 1, "pelan": .5, "pembuka": .5, "mati": 0}[s] for _, s in bagian])
        return x * g * .12 / max(1e-6, np.sqrt(np.mean(x ** 2)))
    return musik.buat(total, bagian, m.get("gaya", "hangat"), m.get("tempo"), m.get("geser", 0))[:int(total * SR)]


def buat(d, jadwal, suara, folder, tujuan):
    """jadwal: [(scene, its timing, start in seconds)]. Writes a loudness-normalised WAV."""
    total = jadwal[-1][2] + jadwal[-1][1]["durasi"]
    N, rng = int(total * SR), np.random.default_rng(4)
    ucap, bunyi = np.zeros(N), np.zeros(N)

    def tambah(ke, at, x, k=1.):
        i = int(at * SR)
        if i < 0:
            x, i = x[-i:], 0
        x = x[:max(0, N - i)]
        ke[i:i + len(x)] += x * k

    for ad, j, s in jadwal:
        for id_, (berkas, _, _) in suara.get(ad["id"], {}).items():
            tambah(ucap, s + j["garis"][id_][0], sf.read(berkas)[0])
        for e in ad["efek_suara"]:
            fn, keras, panjang = EFEK[e["nama"]]
            a = detik(e.get("mulai", 0), j["garis"], j["durasi"])
            lama = detik(e["sampai"], j["garis"], j["durasi"]) - a if panjang and "sampai" in e else j["durasi"] - a if panjang else None
            opsi = {k: v for k, v in e.items() if k not in ("nama", "mulai", "sampai", "keras")}
            tambah(bunyi, s + a, fn(rng, lama, **opsi), e.get("keras", keras))
    mus = _musik(d, total, [(s, ad.get("musik") or "normal") for ad, _, s in jadwal], folder)
    # Music dips to half while someone speaks.
    selubung = np.sqrt(sosfilt(butter(1, 3, "low", fs=SR, output="sos"), ucap ** 2).clip(0))
    mus = .95 * mus * (1 - .5 * np.clip(selubung / .08, 0, 1))
    campur = np.tanh((ucap + mus + bunyi) * 1.05)
    f = int(1.2 * SR)
    campur[-f:] *= np.linspace(1, 0, f)
    lebar, ki, ka = int(.011 * SR), campur.copy(), campur.copy()
    ka[lebar:] += .25 * mus[:-lebar]
    ki[lebar:] -= .1 * mus[:-lebar]
    st = np.stack([ki, ka], 1)
    mentah = tujuan + ".mentah.wav"
    sf.write(mentah, st * .9 / max(1e-6, abs(st).max()), SR)
    _ratakan(mentah, tujuan)
    os.remove(mentah)
    return total


def _ratakan(masuk, keluar):
    """Two-pass loudness normalisation: measure, then apply."""
    saring = f"loudnorm=I={LUFS}:TP={PUNCAK}:LRA=11"
    ukur = subprocess.run(["ffmpeg", "-hide_banner", "-i", masuk, "-af", saring + ":print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True, check=True).stderr
    m = json.loads(re.findall(r"\{[^{}]*\}", ukur)[-1])
    saring += (f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
               f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", masuk, "-af", saring, "-ar", "48000", keluar], check=True)
