from engine.gambar import *

OPSI = {}


def gambar(c, t, o):
    line(c, [(0, 0), (95 + 7 * sin(o["_t"] * 6), 58)], "#8E5836", 14)
