import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_logo_g", os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.py"))
_logo = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_logo)

OPSI = dict(satu=1, nama="GOTONG", tampil=3)
TIGA = (("#3F7FBF", "dompet", "SANGU"), ("#A9714A", "kopi", "KOPI KENALAN"), ("#7D5A9B", "putar", "TIKTUK"))
TEMPAT = ((0, -300), (-250, 130), (250, 130))
JADI = ((0, -84), (-78, 50), (78, 50))


def gambar(c, t, o):
    """Three companies as three discs that run into each other and become GOTONG. Origin: the middle; 760 wide while apart."""
    u = ease(o["satu"], 0, .8)
    n = o["tampil"]
    if u > .7:
        k = back(o["satu"], .7, .3)
        box(c, -230 * k, -206 * k, 460 * k, 460 * k, "#000000", 90, .2)
        box(c, -230 * k, -220 * k, 460 * k, 460 * k, "#FFF9EC", 90)
        box(c, -216 * k, -206 * k, 432 * k, 432 * k, "#C4405A", 80)
    for i, (w, b, nama) in enumerate(TIGA):
        k = back(n, i, .8) if n < i + 1 else 1
        if k <= 0:
            continue
        x, y = (lerp(a, d, u) for a, d in zip(TEMPAT[i], JADI[i]))
        r = lerp(140, 84, u) * k
        el(c, x, y, r + 10, r + 10, "#FFF9EC")
        el(c, x, y, r, r, w)
        c.save()
        c.translate(x, y)
        c.scale(r / 100, r / 100)
        _logo._tanda(c, b, "#FFF9EC", w)
        c.restore()
        if u < .3:
            uk = min(58, 58 * 330 / lebar_teks(c, nama, 58))
            text(c, nama, x, y + 200, uk, "#FFF9EC", tepi="#24304F", a=(1 - u / .3) * cl(k), tebal_tepi=16)
    if o["satu"] >= .85 and o["nama"]:
        text(c, str(o["nama"]), 0, 372, 150, "#FFD84D", tepi="#3A2748", tebal_tepi=26)
