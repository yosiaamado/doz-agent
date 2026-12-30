import importlib.util
import os

from engine import rangka
from engine.gambar import *


def _kit(nama, jenis="property"):
    s = importlib.util.spec_from_file_location("kit_sepuh_" + nama, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_" + jenis, nama + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_kaki, _bangku, _sop, _cak = _kit("kaki_duduk"), _kit("bangku"), _kit("mangkuk_sop"), _kit("cak_gpt", "karakter")
OPSI = dict(nomor=0, jumlah=1, jarak=150, sebaris=6, duduk=False, pegang="", ekspresi="senyum", lirik=.8, kaki=True)


def _pendek(c, h):
    c.new_path()
    c.move_to(-97, 14)
    c.curve_to(-110, -78, -60, -106, 0, -106)
    c.curve_to(60, -106, 110, -78, 97, 14)
    c.curve_to(92, -40, 60, -62, 0, -66)
    c.curve_to(-60, -62, -92, -40, -97, 14)
    col(c, h)
    c.fill()


def _botak(c, h):
    for q in (-1, 1):
        el(c, q * 88, -8, 21, 37, h)


def _peci(c, h):
    _botak(c, "#DAD5D2")
    poly(c, [(-88, -44), (-78, -120), (78, -120), (88, -44)], h)
    el(c, 0, -120, 78, 15, h)
    box(c, -89, -58, 178, 15, "#000000", 6, .22)


def _cepol(c, h):
    el(c, 0, -118, 45, 36, h)
    _pendek(c, h)


def _hijab(c, h):
    c.new_path()
    c.arc(0, 0, 108, 0, 2 * pi)
    c.new_sub_path()
    c.arc_negative(0, 7, 78, 2 * pi, 0)
    col(c, h)
    c.fill()
    poly(c, [(-94, 54), (-62, 72), (0, 90), (62, 72), (94, 54), (60, 134), (-60, 134)], h)


def _caping(c, h):
    _botak(c, "#DAD5D2")
    poly(c, [(-150, -40), (0, -152), (150, -40)], h)
    el(c, 0, -40, 150, 17, h)
    for q in (-90, -45, 0, 45, 90):
        line(c, [(0, -146), (q * 1.5, -36)], "#B8914F", 4)


# skin, shade, clothes, darker, trousers or cloth, headgear, its colour, woman
_ORANG = (("#C98F60", "#A97148", "#6FA8D8", "#5789B5", "#3B3F52", _pendek, "#DAD5D2", 0), ("#D9A577", "#BA8560", "#C79BB0", "#A97C93", "#6A4128", _hijab, "#7FB7A4", 1),
          ("#9A6542", "#7E4F31", "#F0B94F", "#D69E38", "#4B4038", _peci, "#23262F", 0), ("#CF9A6A", "#B07D50", "#D98C7A", "#B96F5E", "#5A4668", _cepol, "#DAD5D2", 1),
          ("#8E5A38", "#734528", "#8FC79A", "#6FA97B", "#3A3F52", _pendek, "#C9C3C0", 0), ("#B97F52", "#98643C", "#E9B872", "#C99650", "#7A4B34", _hijab, "#E8A08F", 1),
          ("#A9714A", "#8E5A38", "#E9E2D2", "#C9C0AC", "#2B3450", _caping, "#DDB870", 0), ("#D9A577", "#BA8560", "#8E7AB8", "#73619A", "#4B3563", _cepol, "#EFECE8", 1),
          ("#C08457", "#9C6440", "#C4705A", "#A35745", "#33364C", _peci, "#7A2E1E", 0), ("#A9714A", "#8E5A38", "#5FB0A8", "#48928B", "#5A3525", _hijab, "#FFF3DB", 1),
          ("#7E4F31", "#643C22", "#F0A04B", "#D28433", "#3E4A3A", _pendek, "#EFECE8", 0), ("#CF9A6A", "#B07D50", "#E8849A", "#C96A80", "#6A4128", _cepol, "#C9C3C0", 1))


def _orang(c, i, o):
    kulit, bayang, baju, baju2, celana, rambut, warna, ibu = _ORANG[i % 12]

    def kepala(c, belakang):
        rambut(c, warna)
        for q in (-1, 1):  # wrinkles
            for y in (0, 11):
                line(c, [(q * 63, 3 + y), (q * 76, -1 + y * 1.4)], bayang, 4)
        if not ibu and i % 4 == 0:
            line(c, [(-20, 30), (20, 30)], "#EFECE8", 11)
    C = dict(kulit=kulit, bayang=bayang, baju=baju, baju2=baju2, celana=celana, T=198 - i % 3 * 6, w=78 + i % 4 * 4, kaki=184, dewasa=True, bulu_mata=bool(ibu), rambut=kepala)
    t = o["_t"]
    p = rangka.pose_awal(C)
    e = o["ekspresi"]
    p.update(napas=(6 * abs(sin(t * 7 + i)) if e == "tawa" else 2 * sin(t * 2.4 + i)), kedip=1. if (t + i * .7) % 3.3 < .13 else 0., lirik=[o["lirik"], .1], miring=.03 * sin(t * 1.3 + i),
             mulut={"tawa": "tawa", "senyum": "senyum"}.get(e, "datar"), mata="senang" if e == "tawa" else "buka", kaki=not o["duduk"] and o["kaki"])
    if o["pegang"]:
        p["tangan"] = [[-46, 134], [46, 134]]
    else:
        p["tangan"] = [[-46, C["T"] - 14], [46, C["T"] - 14]] if o["duduk"] else None
    if o["duduk"]:
        _bangku.gambar(c, t, dict(warna=("#D9574A", "#3F8FBF", "#4FA06C", "#F0B94F")[i % 4], gelap=("#B5443A", "#327499", "#3D8155", "#CC9735")[i % 4]))
    rangka.tokoh(c, C, p)
    if o["duduk"]:
        _kaki.gambar(c, t, dict(warna=celana, gelap=celana, sepatu="#3B2A2A"))
    if o["pegang"] == "sop":
        c.save()
        c.translate(0, 120 - C["T"])
        c.scale(.36, .36)
        _sop.gambar(c, t, dict(_sop.OPSI, _t=t, jari=kulit))
        c.restore()
    elif o["pegang"] == "hp":
        c.save()
        c.translate(0, 118 - C["T"])
        box(c, -40, -66, 80, 128, "#23233A", 14)
        box(c, -34, -60, 68, 116, "#BFE3D3", 10)
        c.scale(.27, .27)
        _cak.rambut(c, False)
        for q in (-1, 1):
            el(c, q * 35, 2, 13, 17, TINTA)
        c.restore()
        for q in (-1, 1):
            for j in range(3):
                line(c, [(q * 50, 124 - C["T"] + j * 15), (q * 32, 124 - C["T"] + j * 15)], kulit, 14)


def gambar(c, t, o):
    """Old people without a name, twelve different ones: `nomor` picks one, `jumlah` more of them stand or sit (`duduk`) in rows of `sebaris`, `jarak` apart to the
    left, the next row behind. `pegang`: hp or sop. Origin: the hip of the first, which is the seat of the stool; the floor is 226 lower."""
    for k in sorted(range(int(o["jumlah"])), key=lambda k: -(k // int(o["sebaris"]))):
        baris, x = divmod(k, int(o["sebaris"]))
        c.save()
        c.translate(-x * o["jarak"] - baris * o["jarak"] * .5, -baris * 96)
        c.scale(1 - .08 * baris, 1 - .08 * baris)
        if not o["duduk"]:
            el(c, 0, 200, 92, 12, "#000000", .16)
        _orang(c, k + int(o["nomor"]), o)
        c.restore()
