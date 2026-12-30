from engine.gambar import *

OPSI = dict(tinggi=60)


def gambar(c, t, o):
    """A pinch of salt falling: white grains from two fingers into a bowl. Origin: the fingertips."""
    for i in range(16):
        u = (o["_t"] * 1.5 + i / 16) % 1
        el(c, (i * 37 % 26 - 13) * (.4 + u), u * o["tinggi"], 3.4, 3.4, "#FFFFFF")
