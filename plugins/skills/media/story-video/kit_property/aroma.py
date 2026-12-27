from engine.gambar import *

OPSI = dict(panjang=1080)


def gambar(c, t, o):
    for i in range(3):
        u = cl((t - i * .12) / 1.5)
        if 0 < u < 1:
            p = [(o["panjang"] * (1 - u) + j * 26, -i * 46 + 18 * sin(j * .55 + o["_t"] * 7)) for j in range(9)]
            line(c, p, "#FFFFFF", 13, .75 * sin(pi * u))
