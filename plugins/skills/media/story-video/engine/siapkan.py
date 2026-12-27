"""Checks what this machine is missing; installs into ~/.story-video only when told to."""
import ctypes.util
import hashlib
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import venv

from engine.kit import RUMAH

_RILIS = "https://github.com/k2-fsa/sherpa-onnx/releases/download"
MODEL_URL = f"{_RILIS}/tts-models/vits-piper-id_ID-news_tts-medium.tar.bz2"
MODEL_SHA = "634b0169fe41c368e9fafe128f30647f9e0301e852ce503cd78146db524f1f12"
MODEL = os.path.join(RUMAH, "model", "id_ID-news_tts-medium.onnx")
DENGAR_URL = f"{_RILIS}/asr-models/sherpa-onnx-whisper-small.tar.bz2"
DENGAR_SHA = "486a46afbb7ba798507190ffe02fea2dd726049af212e774537efac6afb210a6"
DENGAR = os.path.join(RUMAH, "model", "whisper-small")
DENGAR_ISI = ("small-encoder.int8.onnx", "small-decoder.int8.onnx", "small-tokens.txt")
SYARAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "requirements.txt")
MODUL = "numpy scipy cv2 soundfile yaml piper sherpa_onnx".split()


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
    if not all(os.path.exists(os.path.join(DENGAR, f)) for f in DENGAR_ISI):
        kurang.append(("speech recognition for quality control (Whisper small)", f"640 MB download, 375 MB kept in {DENGAR}", True))
    return kurang


def _ambil(url, sha, isi):
    """Downloads an archive, checks it, and reads only the files named in isi: {end of name: destination}."""
    h = hashlib.sha256()
    with tempfile.TemporaryFile() as f:
        with urllib.request.urlopen(url, timeout=300) as r:
            while blok := r.read(1 << 20):
                h.update(blok)
                f.write(blok)
        if h.hexdigest() != sha:
            sys.exit(f"{url} does not match its expected checksum; nothing was installed")
        f.seek(0)
        sisa = dict(isi)
        with tarfile.open(fileobj=f, mode="r|bz2") as t:
            for m in t:
                akhir = next((k for k in sisa if m.name.endswith("/" + k)), None)
                if not akhir:
                    continue
                tujuan = sisa.pop(akhir)
                os.makedirs(os.path.dirname(tujuan), exist_ok=True)
                with open(tujuan + ".tmp", "wb") as o:
                    shutil.copyfileobj(t.extractfile(m), o)
                os.replace(tujuan + ".tmp", tujuan)
                if not sisa:
                    break
    if sisa:
        sys.exit(f"{url} lacks {', '.join(sisa)}")


def pasang(catat=print):
    os.makedirs(RUMAH, exist_ok=True)
    if _modul_kurang(python_venv()):
        catat("[siapkan] python packages ...")
        venv.create(os.path.join(RUMAH, "venv"), with_pip=True)
        subprocess.run([python_venv(), "-m", "pip", "install", "-q", "--disable-pip-version-check", "-r", SYARAT], check=True)
    if not os.path.exists(MODEL):
        catat("[siapkan] voice model ...")
        nama = os.path.basename(MODEL)
        _ambil(MODEL_URL, MODEL_SHA, {nama + ".json": MODEL + ".json", nama: MODEL})
    if not all(os.path.exists(os.path.join(DENGAR, f)) for f in DENGAR_ISI):
        catat("[siapkan] speech recognition, unpacking takes a few minutes ...")
        _ambil(DENGAR_URL, DENGAR_SHA, {f: os.path.join(DENGAR, f) for f in DENGAR_ISI})
