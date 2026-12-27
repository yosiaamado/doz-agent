from engine.gambar import *

OPSI = dict(warna="#C9D4FF")


def gambar(c, t, o):
    for i in range(3):
        u = (t / 2.6 + i / 3) % 1
        text(c, "z", u * 110 + 12 * sin(u * 7), -u * 200, 34 + u * 38, o["warna"], a=sin(pi * u) * .8 * min(1, t))
