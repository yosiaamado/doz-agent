from engine.gambar import *

OPSI = dict(x=172, y=-66, kuat=30, laju=23, sisi="kanan")


def gerak(p, t, u, o):
    k = p["ciri"]["w"] / 98
    i, q = (1, 1) if o["sisi"] == "kanan" else (0, -1)
    a, b = p["tangan"][i]
    g = o["kuat"] * sin(p["_t"] * o["laju"])
    p["tangan"][i] = [lerp(a, q * (o["x"] + .25 * abs(g)) * k, u), lerp(b, o["y"] + g, u)]
