import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_kotak_video", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kotak_video.py"))
_kv = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_kv)
OPSI = dict(error=0, jalan=1, laju=1.)


def gambar(c, t, o):
    """Dito's deleting program, 348 x 218 around the origin: made for the screen of `laptop`."""
    s = o["_t"] * o["laju"] if o["jalan"] else 0
    c.save()
    rr(c, -174, -109, 348, 218, 5)
    c.clip()
    box(c, -174, -109, 348, 218, "#1E2233")
    box(c, -174, -109, 348, 34, "#2F8078")
    text(c, "PENGHAPUS VIDEO", 0, -84, 23, "#FFF9EC")
    for i in range(8):  # boxes move to the right, get their cross under the lens and drop into the bin
        x = -210 + (i * 56 + s * 90) % 448
        y, a = -28, 0.
        if x > 96:
            f = cl((x - 96) / 60)
            y, a = -28 + 104 * f * f, 1.4 * f
        if x > 160:
            continue
        c.save()
        c.translate(x if x < 96 else 96 + (x - 96) * .5, y)
        c.rotate(a)
        _kv.kotak(c, 46, cl((x + 10) / 40))
        c.restore()
    c.new_path()  # lens
    c.arc(0, -28, 36, 0, 2 * pi)
    garis(c, "#FFD84D", 7)
    line(c, [(26, -2), (46, 20)], "#FFD84D", 10)
    poly(c, [(88, 56), (164, 56), (154, 106), (98, 106)], "#5B6275")  # bin
    box(c, 82, 48, 88, 12, "#7B8296", 5)
    box(c, -150, 66, 210, 18, "#3A3F55", 9)  # progress
    box(c, -150, 66, 30 + 170 * (.5 + .5 * sin(s * .7)), 18, "#FFD84D", 9)
    e = o["error"]
    if e > 0:
        nyala = .82 + .18 * (int(o["_t"] * 4) % 2)
        box(c, -174, -109, 348, 218, "#C4281C", 0, e)
        poly(c, [(0, -92), (52, -8), (-52, -8)], "#FFD84D", e * nyala)
        text(c, "!", 0, -18, 62, "#C4281C", a=e)
        text(c, "ERROR", 0, 66, 78, "#FFFFFF", a=e)
    c.restore()
