from engine.gambar import *

OPSI = dict(x=4, y=124, laju=9)


def gerak(p, t, u, o):
    k = p["ciri"]["w"] / 76
    a, b = p["tangan"][1]
    s = p["_t"] * o["laju"]
    p["tangan"][1] = [lerp(a, (o["x"] + 13 * sin(s * .37) + 5 * sin(s)) * k, u), lerp(b, o["y"] + 6 * sin(s * 1.7), u)]
