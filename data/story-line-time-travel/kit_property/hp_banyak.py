import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_ponsel_banyak", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ponsel.py"))
_ponsel = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_ponsel)

OPSI = dict(jadi=0, kolom=5, baris=7, jarak=196, tinggi=236, warna="#3F7FBF")


def gambar(c, t, o):
    """Rows of phones, dark until their money is back: then the screen lights up with a green tick. Origin: the middle."""
    k, b = int(o["kolom"]), int(o["baris"])
    n = k * b
    urut = list(range(n))
    random.Random(7).shuffle(urut)
    for i in range(n):
        x, y = (i % k - (k - 1) / 2) * o["jarak"], (i // k - (b - 1) / 2) * o["tinggi"]
        u = cl((o["jadi"] * (n + 4) - urut[i]) / 4)
        c.save()
        c.translate(x, y)
        c.scale(.92, .92)
        if u > 0:
            el(c, 0, 0, 96 * u, 128 * u, "#FFE9A8", .28)
        s = 1 + .12 * sin(pi * u)
        c.scale(s, s)
        _ponsel.gambar(c, t, dict(_ponsel.OPSI, layar="sangu" if u > 0 else "mati", warna=o["warna"], maju=u, _t=o["_t"], _isi=None))
        c.restore()
