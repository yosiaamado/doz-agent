import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_nota", os.path.join(os.path.dirname(os.path.abspath(__file__)), "nota.py"))
_nota = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_nota)

OPSI = dict(judul="PENYAKIT BARU\nDITEMUKAN\nDI LUAR NEGERI", tanggal="31 DES 2019", lingkar=0, foto=True)


def gambar(c, t, o):
    """Phone with a news page: date, headline, a globe. Same size and origin as `ponsel`: 116 x 216, its centre."""
    box(c, -58, -108, 116, 216, "#23233A", 24)
    c.save()
    rr(c, -52, -102, 104, 204, 18)
    c.clip()
    box(c, -52, -102, 104, 204, "#FFFDF6")
    box(c, -52, -102, 104, 38, "#D9432F")
    text(c, "BERITA", 0, -69, 17, "#FFF9EC")
    text(c, str(o["tanggal"]), 0, -44, 15.5, "#24304F")
    if not o["foto"]:  # headline only, as large as the page allows
        for i, s in enumerate(str(o["judul"]).split("\n")):
            text(c, s, 0, -14 + i * 25, min(22, 22 * 94 / lebar_teks(c, s or "-", 22)), "#23233A" if i < 2 else "#C4302B")
        c.restore()
        return box(c, -16, -96, 32, 8, "#15151F", 4)
    for i, s in enumerate(str(o["judul"]).split("\n")):
        text(c, s, 0, -18 + i * 17, min(16, 16 * 96 / lebar_teks(c, s or "-", 16)), "#23233A")
    box(c, -46, 26, 92, 70, "#BFD8E6", 6)  # the picture: the world, and nobody knows yet
    el(c, 0, 61, 27, 27, "#4E8FB8")
    for x, y, a, b in ((-10, 52, 10, 7), (9, 66, 11, 8), (-8, 74, 6, 4), (14, 48, 5, 4)):
        el(c, x, y, a, b, "#57A96C")
    text(c, "?", 0, 74, 38, "#FFD84D", tepi="#24304F", tebal_tepi=5)
    c.restore()
    box(c, -16, -96, 32, 8, "#15151F", 4)
    if o["lingkar"] > 0:
        c.save()
        c.translate(0, -50)
        c.scale(.19, .19)
        _nota.lingkaran(c, 0, 0, 268, 72, o["lingkar"])
        c.restore()
