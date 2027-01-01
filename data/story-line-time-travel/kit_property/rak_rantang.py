import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_rantang_rak", os.path.join(os.path.dirname(os.path.abspath(__file__)), "rantang.py"))
_rantang = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_rantang)

OPSI = dict(pudar=0, nama=0, jumlah=11)
NAMA = ("BU TUTI", "PAK JO", "MBAK SRI", "BU LINA", "MAS EKO", "BU ANI", "PAK HADI", "BU YATI", "MBAK WI", "PAK UDIN", "BU MIRA",
        "BU ENDAH", "PAK RT", "BU ROS", "MAS ADI", "BU NUR", "PAK TEO", "MBAK IKA", "BU SUM", "PAK DIN", "BU LILI", "MAS ARI")


def gambar(c, t, o):
    """Everything on the two boards of `dapur_rantang`. `pudar`: one by one they stop existing, from the right. Origin: 0, 0 of the world."""
    n = o["jumlah"]
    for k in range(2 * n):
        a = 1 - cl(o["pudar"] * (2 * n + 5) / 6 - (2 * n - 1 - k) / 6)
        if a <= 0:
            continue
        i, y = k % n, (286, 462)[k // n]
        c.save()
        c.translate(380 + (i + .5) * 1160 / n, y)
        if a < 1:
            c.push_group()
        c.scale(.46, .46)
        _rantang.gambar(c, 0, _rantang.OPSI)
        if o["nama"] > 0:  # who cooked it
            v = cl(o["nama"] * 4 - k * 3 / (2 * n))
            if v > 0:
                box(c, -102, -172, 204, 62, "#FFF6B8", 8, v)
                s = NAMA[k % len(NAMA)]
                text(c, s, 0, -126, min(46, 46 * 186 / lebar_teks(c, s, 46)), "#24304F", a=v)
        if a < 1:
            c.pop_group_to_source()
            c.paint_with_alpha(a)
        c.restore()
