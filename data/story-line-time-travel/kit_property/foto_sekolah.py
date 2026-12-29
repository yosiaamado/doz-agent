import importlib.util
import os

from engine.ekspresi import EKSPRESI
from engine.gambar import *
from engine.rangka import pose_awal, tangan_santai, tokoh

OPSI = dict(lebar=150, tinggi=140)
_AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
_MODUL = {}


def _modul(folder, nama):
    if nama not in _MODUL:
        s = importlib.util.spec_from_file_location("foto_sekolah_" + nama, os.path.join(_AKAR, folder, nama + ".py"))
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        _MODUL[nama] = m
    return _MODUL[nama]


def _orang(c, nama, x, y, skala, ekspresi):
    """One frozen person: no voice, no blink, no breath."""
    C = _modul("kit_karakter", nama).VARIAN["sekolah"]
    p = {**pose_awal(C), **EKSPRESI[ekspresi], "skala": skala, "kaki": False, "tangan": tangan_santai(C)}
    c.save()
    c.translate(x, y)
    tokoh(c, C, p)
    c.restore()


def gambar(c, t, o):
    """Ratih and Arga in school uniform, framed on Ibu's wall. Origin: the middle of the picture."""
    f = _modul("kit_property", "foto")

    def isi(c):
        _orang(c, "ratih", -34, 146, .42, "senyum")
        _orang(c, "arga", 38, 150, .38, "senang")
    f.gambar(c, t, {**f.OPSI, **o, "tempat": "sekolah", "_isi": isi})
