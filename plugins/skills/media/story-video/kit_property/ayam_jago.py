from engine.gambar import *

OPSI = dict(kokok=0)


def gambar(c, t, o):
    kk = max(0, sin((o["_t"] - .3) * 3.4)) * o["kokok"]
    el(c, 0, -28, 38, 27, "#FFF3DB")
    poly(c, [(-24, -40), (-66, -78), (-58, -20)], "#3FA6A0")
    c.save()
    c.translate(24, -44)
    c.rotate(-.5 * kk)
    line(c, [(0, 6), (12, -26)], "#FFF3DB", 22)
    el(c, 14, -36, 16, 15, "#FFF3DB")
    for i in range(3):
        el(c, 8 + i * 7, -53, 6, 8, "#D9372F")
    poly(c, [(28, -42), (46, -36 - 6 * kk), (28, -32)], "#F0B429")
    el(c, 18, -39, 3, 3, TINTA)
    c.restore()
    line(c, [(-4, -4), (-4, 8)], "#F0B429", 5)
    line(c, [(8, -4), (8, 8)], "#F0B429", 5)
