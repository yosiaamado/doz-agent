import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_arloji_tos", os.path.join(os.path.dirname(os.path.abspath(__file__)), "arloji.py"))
_arloji = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_arloji)
OPSI = dict(maju=1, jam="09.41", lengan="#222A42", manset="#FFFFFF", lengan2="#C3D8E6")


def _tangan(c, q, k, b):
    """Palm and fingers seen from the side of the thumb, palm at x 0."""
    line(c, [(q * 118, 330), (q * 58, 40)], k, 118)
    for i, (x, y) in enumerate(((92, -236), (66, -262), (42, -250))):
        line(c, [(q * 58, -30), (q * x, y)], b if i == 0 else k, 60)
    line(c, [(q * 78, -10), (q * 78, -200)], b, 5, .6)
    line(c, [(q * 40, 40), (q * 40, -230)], k, 62)
    line(c, [(q * 96, 60), (q * 176, -46)], k, 56)
    el(c, q * 62, 30, 66, 96, k)
    c.new_path()
    c.arc(q * 92, 52, 44, 2.2 if q > 0 else .1, 3.6 if q > 0 else 1.2)
    garis(c, b, 6)


def gambar(c, t, o):
    """The high-five itself, over the whole screen: Arga's hand from the left, Dito's from the right, a burst when they meet (`maju` 0 to 1). Origin: where the palms touch."""
    u = o["maju"]
    j = 520 * (1 - cl(u / .45)) ** 1.6
    v = cl((u - .45) / .55)
    if v > 0:
        for i in range(16):
            a = i * pi / 8 + .1
            r0, r1 = 210 + 160 * v, 420 + (430 if i % 2 else 250) * back(v, 0, 1)
            poly(c, [(r0 * cos(a - .06), r0 * sin(a - .06) - 60), (r1 * cos(a), r1 * sin(a) - 60), (r0 * cos(a + .06), r0 * sin(a + .06) - 60)], "#FFFFFF" if i % 2 else "#FFD84D")
    for q, k, b in ((-1, "#D99A68", "#BC7D4E"), (1, "#A9714A", "#8E5A38")):
        c.save()
        c.translate(q * j, j * .35)
        line(c, [(q * 330, 1150), (q * 118, 330)], k, 118)
        if q < 0:
            line(c, [(-340, 1190), (-176, 590)], o["lengan"], 178)
            c.save()
            c.translate(-166, 556)
            c.rotate(-.27)
            box(c, -96, -30, 192, 62, o["manset"], 14)
            c.restore()
            c.save()
            c.translate(-134, 420)
            c.rotate(-.27)
            box(c, -66, -26, 132, 52, "#7A4B34", 8)
            c.rotate(.27)
            c.scale(.62, .62)
            _arloji.gambar(c, t, dict(_arloji.OPSI, tali=False, tahun="", jam=o["jam"], gores=True))
            c.restore()
        else:
            line(c, [(350, 1230), (300, 1040)], o["lengan2"], 190)
        _tangan(c, q, k, b)
        c.restore()
