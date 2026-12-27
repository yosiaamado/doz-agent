from engine.gambar import *

OPSI = {}


def gambar(c, t, o):
    for x, y in ((-62, 26), (62, 26), (0, -32)):
        poly(c, [(x - 40, y - 24), (x + 40, y - 24), (x + 56, y + 28), (x - 56, y + 28)], "#F0B429")
        poly(c, [(x - 40, y - 24), (x + 40, y - 24), (x + 36, y - 12), (x - 36, y - 12)], "#FFE08A")
