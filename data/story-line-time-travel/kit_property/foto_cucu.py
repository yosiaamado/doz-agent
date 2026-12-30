import importlib.util
import os

from engine import rangka
from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_wulan_foto", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_karakter", "wulan.py"))
_w = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_w)
OPSI = dict(centang=0, ada=7, awan=False)


def _laki(c, belakang, h=TINTA):
    c.new_path()
    c.move_to(-98, 10)
    c.curve_to(-112, -84, -50, -112, 0, -110)
    c.curve_to(56, -112, 112, -80, 98, 10)
    c.curve_to(80, -46, 20, -60, -30, -52)
    c.curve_to(-60, -46, -86, -30, -98, 10)
    col(c, h)
    c.fill()


def _kepang(c, belakang):
    for q in (-1, 1):
        for i in range(3):
            el(c, q * 104, 20 + i * 34, 19, 22, TINTA)
        el(c, q * 100, -8, 14, 12, "#E8547C")
    _laki(c, False)


def _jambul(c, belakang):
    for x, y in ((-24, -96), (0, -108), (24, -96)):
        el(c, x, y, 16, 22, TINTA)


def _topi(c, belakang):
    _laki(c, False)
    c.new_path()
    c.arc(0, -44, 98, pi, 2 * pi)
    c.close_path()
    col(c, "#D9432F")
    c.fill()
    box(c, -20, -56, 140, 20, "#B5321F", 9)


def _hijab(c, belakang):
    c.new_path()
    c.arc(0, 0, 108, 0, 2 * pi)
    c.new_sub_path()
    c.arc_negative(0, 7, 78, 2 * pi, 0)
    col(c, "#8FC7D8")
    c.fill()
    poly(c, [(-94, 54), (-62, 72), (0, 90), (62, 72), (94, 54), (60, 134), (-60, 134)], "#8FC7D8")


_CUCU = ((None, "#FFFDF6", "#F3C9B5"), (_laki, "#3F8FBF", "#CDE8B5"), (_kepang, "#F0B94F", "#BFE0DA"), (_topi, "#4FA06C", "#F6DC8B"),
         (_hijab, "#E8849A", "#E3D3F0"), (_jambul, "#8E7AB8", "#FAD2B8"), (lambda c, b: _laki(c, b, "#5A3525"), "#E8843B", "#BFD8EE"))


def gambar(c, t, o):
    """Mbah's seven grandchildren in round frames, Wulan first with a green tick (`centang` 0 to 1). `ada`: how many have appeared. `awan`: a white speech bubble behind them. Origin: the middle; 700 x 420."""
    if o["awan"]:
        k = cl(o["ada"])
        poly(c, [(-20, 210), (90, 210), (40, 300)], "#FFFFFF", k)
        box(c, -390, -226, 780, 452, "#FFFFFF", 90, k)
    for i, (rambut, baju, latar) in enumerate(_CUCU):
        u = cl(o["ada"] - i)
        if u < .08:  # smaller is a speck, and cairo dies at a scale of 0
            continue
        x, y = (-270 + i * 180, -104) if i < 4 else (-180 + (i - 4) * 180, 104)
        c.save()
        c.translate(x, y)
        c.scale(u, u)
        el(c, 0, 4, 88, 88, "#000000", .15)
        el(c, 0, 0, 86, 86, "#E3B65A")
        el(c, 0, 0, 76, 76, latar)
        c.new_path()
        c.arc(0, 0, 76, 0, 2 * pi)
        c.clip()
        C = dict(_w.VARIAN["sekolah"], T=190, kaki=10) if rambut is None else dict(kulit="#D99F6E", bayang="#BA8050", baju=baju, baju2=baju, celana=baju, T=190, w=70, kaki=10, rambut=rambut)
        p = rangka.pose_awal(C)
        p.update(kaki=False, skala=.6, mulut="senyum", mata="senang" if i % 3 == 1 else "buka")
        c.translate(0, 58 + 190 * .6)
        rangka.tokoh(c, C, p)
        c.restore()
    v = o["centang"]
    if v > .05:
        c.save()
        c.translate(-206, -44)
        k = max(.05, back(v, 0, 1))
        c.scale(k, k)
        el(c, 0, 0, 42, 42, "#FFFFFF")
        el(c, 0, 0, 36, 36, "#3FA66B")
        line(c, [(-17, 1), (-4, 15), (19, -14)], "#FFFFFF", 11)
        c.restore()
