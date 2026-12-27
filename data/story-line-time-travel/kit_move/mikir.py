from engine.gambar import *

OPSI = {}


def gerak(p, t, u, o):
    k, T = p["ciri"]["w"] / 82, p["ciri"]["T"]
    ketuk = 5 * max(0, sin(p["_t"] * 5))
    for i, (x, y) in enumerate(((44 * k, min(150, T * .6)), (38 * k, 14 - ketuk))):
        a, b = p["tangan"][i]
        p["tangan"][i] = [lerp(a, x, u), lerp(b, y, u)]
    p["miring"] += (.08 + .02 * sin(p["_t"] * 1.6)) * u
    p["tangan_depan"] = p["tangan_depan"] or u > .3
