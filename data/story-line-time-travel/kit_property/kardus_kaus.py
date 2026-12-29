import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_kaus", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kaus_kambing.py"))
_kaus = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_kaus)

OPSI = dict(susun=[2, 1], buka=False, teks="KAUS KAMBING")


def _satu(c, x, y, i, o):
    g = (i * 37) % 11 - 5
    box(c, x - 118 + g, y - 170, 236, 168, "#C99E64", 6)
    box(c, x + 74 + g, y - 170, 44, 168, "#A97F48", 6, .45)
    box(c, x - 118 + g, y - 170, 236, 12, "#D9B27C", 4)
    box(c, x - 18 + g, y - 170, 36, 60, "#E3C79A", 0, .8)
    _kaus.cetak(c, x - 66 + g, y - 84, .34)
    for j, s in enumerate(str(o["teks"]).split()):
        text(c, s, x + 42 + g, y - 84 + j * 28, 22, "#5B4126")


def gambar(c, t, o):
    """A stack of closed boxes with the goat on them. Origin: the floor under its middle; a box is 236 x 170."""
    n = 0
    el(c, 0, 0, 126 * max(o["susun"]), 14, "#000000", .15)
    for baris, jumlah in enumerate(o["susun"]):
        for k in range(int(jumlah)):
            x, y = (k - (jumlah - 1) / 2) * 246, -baris * 170
            if o["buka"] and baris == len(o["susun"]) - 1 and k == int(jumlah) - 1:  # shirts sticking out of the top one
                for j in range(3):
                    box(c, x - 92 + j * 6, y - 222 + j * 20, 180, 40, _kaus.WARNA if j % 2 == 0 else _kaus.GELAP, 14)
            _satu(c, x, y, n, o)
            n += 1
