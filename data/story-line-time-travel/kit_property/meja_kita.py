from engine.gambar import *

OPSI = dict(lebar=1100, tinggi=900, warna="#5A3F33", tepi="#7A5A48")


def gambar(c, t, o):
    w, h = o["lebar"] / 2, o["tinggi"]
    poly(c, [(-w, 0), (w, 0), (w * 1.9, h), (-w * 1.9, h)], o["warna"])
    for i in (-2, -1, 0, 1, 2):
        line(c, [(i * w * .4, 14), (i * w * .76, h)], "#000000", 4, .1)
    box(c, -w - 6, -10, 2 * w + 12, 22, o["tepi"], 10)
