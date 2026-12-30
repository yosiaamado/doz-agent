import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_ayam_helm_hp", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ayam_helm.py"))
_ayam = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_ayam)

OPSI = dict(nama="AYAM", aplikasi="GOJAG", bintang=1, maju=1, warna="#2E8453")


def gambar(c, t, o):
    """A phone with the rating a driver got. Same size and origin as `ponsel`: 116 x 216, its centre."""
    box(c, -58, -108, 116, 216, "#23233A", 24)
    c.save()
    rr(c, -52, -102, 104, 204, 18)
    c.clip()
    box(c, -52, -102, 104, 204, "#FFFDF6")
    box(c, -52, -102, 104, 38, o["warna"])
    text(c, str(o["aplikasi"]), 0, -70, 18, "#FFF9EC")
    el(c, 0, -22, 33, 33, o["warna"])
    c.save()
    c.new_path()
    c.arc(0, -22, 30, 0, 2 * pi)
    c.clip()
    el(c, 0, -22, 30, 30, "#BFE3EE")
    c.translate(6, 14)
    c.scale(.235, .235)
    _ayam.ayam(c, {**_ayam.OPSI, "_t": 0})
    c.restore()
    text(c, "PENUMPANG", 0, 26, 11.5, "#6E6E7A")
    text(c, str(o["nama"]), 0, 47, min(23, 23 * 94 / lebar_teks(c, str(o["nama"]), 23)), "#24304F")
    for i in range(5):
        bintang(c, -38 + i * 19, 71, 9.5, "#DAD2C2")
        if i < o["bintang"]:
            k = back(cl(o["maju"]), 0, 1) if o["maju"] < 1 else 1
            bintang(c, -38 + i * 19, 71, 9.5 * k, "#F0B429") if k > 0 else None
    c.restore()
    box(c, -16, -96, 32, 7, "#15151F", 4)
