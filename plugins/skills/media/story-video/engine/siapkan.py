"""Checks what this machine is missing; installs into ~/.story-video only when told to."""
import ctypes.util
import hashlib
import io
import os
import shutil
import subprocess
import sys
import tarfile
import urllib.request
import venv

from engine.kit import RUMAH

MODEL_URL = "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-id_ID-news_tts-medium.tar.bz2"
MODEL_SHA = "634b0169fe41c368e9fafe128f30647f9e0301e852ce503cd78146db524f1f12"
MODEL = os.path.join(RUMAH, "model", "id_ID-news_tts-medium.onnx")
SYARAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "requirements.txt")
MODUL = "numpy scipy cv2 soundfile yaml piper".split()


def python_venv():
    return os.path.join(RUMAH, "venv", *(("Scripts", "python.exe") if os.name == "nt" else ("bin", "python")))


def _modul_kurang(py):
    if not os.path.exists(py):
        return MODUL + ["cairo"]
    uji = ("import importlib.util as u;"
           f"k=[m for m in {MODUL!r} if not u.find_spec(m)];"
           "k+=[] if u.find_spec('cairo') or u.find_spec('cairocffi') else ['cairo'];print(' '.join(k))")
    return subprocess.run([py, "-c", uji], capture_output=True, text=True).stdout.split()


def periksa():
    """[(what is missing, how it gets installed, whether --pasang does it)]"""
    kurang = []
    for alat in ("ffmpeg", "ffprobe"):
        if not shutil.which(alat):
            kurang.append((alat, "install ffmpeg with the system package manager and put it on PATH", False))
    if os.name != "nt" and not ctypes.util.find_library("cairo"):
        kurang.append(("libcairo", "apt install libcairo2, or brew install cairo", False))
    m = _modul_kurang(python_venv())
    if m:
        kurang.append((f"python packages ({', '.join(m)})", f"about 400 MB into {os.path.join(RUMAH, 'venv')}", True))
    if not os.path.exists(MODEL):
        kurang.append(("Indonesian Piper voice", f"67 MB download into {os.path.dirname(MODEL)}", True))
    return kurang


def pasang(catat=print):
    os.makedirs(RUMAH, exist_ok=True)
    if _modul_kurang(python_venv()):
        catat("[siapkan] python packages ...")
        venv.create(os.path.join(RUMAH, "venv"), with_pip=True)
        subprocess.run([python_venv(), "-m", "pip", "install", "-q", "--disable-pip-version-check", "-r", SYARAT], check=True)
    if not os.path.exists(MODEL):
        catat("[siapkan] voice model ...")
        with urllib.request.urlopen(MODEL_URL, timeout=300) as r:
            isi = r.read()
        if hashlib.sha256(isi).hexdigest() != MODEL_SHA:
            sys.exit("the voice download does not match its expected checksum; nothing was installed")
        os.makedirs(os.path.dirname(MODEL), exist_ok=True)
        with tarfile.open(fileobj=io.BytesIO(isi)) as t:
            for akhir in (".onnx.json", ".onnx"):  # only these two files are read out of the archive
                nama = next(n for n in t.getnames() if n.endswith("id_ID-news_tts-medium" + akhir))
                sementara = MODEL + ".tmp"
                with open(sementara, "wb") as f:
                    f.write(t.extractfile(nama).read())
                os.replace(sementara, MODEL + (".json" if akhir.endswith("json") else ""))
