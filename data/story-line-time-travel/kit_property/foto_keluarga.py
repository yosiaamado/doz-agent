import importlib.util
import os

from engine.ekspresi import EKSPRESI
from engine.gambar import *
from engine.rangka import pose_awal, tokoh

OPSI = dict(siapa="pengantin", lebar=900, tinggi=980, jari="", bingkai="cetak", sorot=0)
_KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
_MODUL = {}


def _kit(jenis, nama):
    if (jenis, nama) not in _MODUL:
        s = importlib.util.spec_from_file_location(f"kit_{jenis}_{nama}", os.path.join(_KIT, f"kit_{jenis}", nama + ".py"))
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        _MODUL[jenis, nama] = m
    return _MODUL[jenis, nama]


def benda(c, nama, x, y, k, **o):
    m = _kit("property", nama)
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    m.gambar(c, 0, {**m.OPSI, "_t": 0, "_isi": lambda c: None, "_catat": lambda *a: None, **o})
    c.restore()


def orang(c, siapa, varian, x, y, k, ekspresi="senyum", ganti=None, **pose):
    """Someone from the kit who holds still: a photo neither blinks nor talks."""
    C = {**_kit("karakter", siapa).VARIAN[varian], **(ganti or {})}
    p = {**pose_awal(C), **EKSPRESI[ekspresi], "skala": k, "tangan": None, **pose}
    c.save()
    c.translate(x, y)
    tokoh(c, C, p)
    c.restore()


def _pengantin(c):
    """Stage photo: groom, bride, the mother on her chair, and beside her the father's chair with nobody on it. 1000 x 1000 around the origin."""
    c.save()
    c.translate(-960 * .84, -440 * .84 - 150)
    c.scale(.84, .84)
    _kit("latar", "pelaminan").hiasan(c)
    c.restore()
    box(c, -900, 190, 1800, 900, "#A83A48")
    box(c, -900, 184, 1800, 12, "#E3B65A")
    tangan = [[-74, 214], [74, 214]]
    orang(c, "rian", "pengantin", -312, 190, .92, tangan=tangan)
    benda(c, "lengan_panjang", -312, 190, .92, tangan=tangan, T=205, w=84, warna="#F4E9CF", manset="#C98F2B", kulit="#A9714A")
    orang(c, "keluarga_dito", "istri", -124, 278, .9, ekspresi="senang", tangan=[[-52, 190], [52, 190]])
    for x in (78, 318):
        benda(c, "kursi_emas", x, 214, .78)
    orang(c, "keluarga_dito", "ibu_duduk", 78, 214, .84, kaki=False, tangan=[[-50, 190], [50, 190]])
    benda(c, "kaki_duduk_rok", 78, 214, .78, warna="#6A4128", gelap="#573420", kulit="#A9714A")


def _ayah(c):
    """Years ago, at home: the father in the middle, Dito and Rian as boys, his hands on their shoulders."""
    benda(c, "foto", 0, 0, 1, tempat="rumah", bingkai=False, lebar=1400, tinggi=1100)
    orang(c, "keluarga_dito", "ayah", 0, 330, 1.3, tangan=[[-140, 128], [140, 128]])
    orang(c, "dito", "biasa", -222, 420, .86, ekspresi="senang")
    orang(c, "rian", "pengantin", 222, 440, .78, ekspresi="tawa",
          ganti=dict(baju="#F0B45A", baju2="#D99A3E", celana="#4E7FA8", motif=lambda c, belakang: box(c, -140, 70, 280, 34, "#FFF3DB")))


def _rian(c):
    """Rian's face for a phone screen."""
    box(c, -900, -900, 1800, 1800, "#F3C9B5")
    orang(c, "rian", "pengantin", 0, 700, 2.5)


def gambar(c, t, o):
    """A printed photo that never moves. Origin: its centre."""
    w, h = o["lebar"], o["tinggi"]
    if o["sorot"] > 0:
        glow(c, 0, 0, w, "#FFE9A8", .4 * o["sorot"])
    if o["bingkai"] == "kayu":
        box(c, -w / 2 - 40, -h / 2 - 30, w + 80, h + 80, "#000000", 18, .2)
        box(c, -w / 2 - 40, -h / 2 - 40, w + 80, h + 80, "#8E5836", 18)
        box(c, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, "#FFFDF6", 6)
    elif o["bingkai"]:
        box(c, -w / 2 - 16, -h / 2 - 8, w + 60, h + 70, "#000000", 8, .2)
        box(c, -w / 2 - 26, -h / 2 - 26, w + 52, h + 52, "#FFFDF6", 8)
    c.save()
    c.rectangle(-w / 2, -h / 2, w, h)
    c.clip()
    k = max(w / 900, h / 980)
    c.scale(k, k)
    {"pengantin": _pengantin, "ayah": _ayah, "rian": _rian}[o["siapa"]](c)
    c.restore()
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * (w / 2 + 40), h * .2 + i * w * .062), (q * (w / 2 - 16), h * .19 + i * w * .062)], o["jari"], w * .058)
