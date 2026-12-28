from engine.gambar import *

OPSI = dict(laju=9, sisi="kanan")


def gerak(p, t, u, o):
    i, q = (1, 1) if o["sisi"] == "kanan" else (0, -1)
    k, s = p["ciri"]["w"] / 82, p["_t"] * o["laju"]
    a, b = p["tangan"][i]
    x, y = q * (134 * k + 15 * cos(s)), -106 + 15 * sin(s)
    p["tangan"][i] = [lerp(a, x, u), lerp(b, y, u)]
