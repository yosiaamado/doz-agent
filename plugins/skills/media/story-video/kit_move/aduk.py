from engine.gambar import *

OPSI = {}


def gerak(p, t, u, o):
    k, s = p["ciri"]["w"] / 82, sin(p["_t"] * 6) * u
    p["tangan"] = [[-95 * k, 150 * k], [(150 + 22 * s) * k, (95 + 8 * s) * k]]
