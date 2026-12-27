from engine.gambar import *

OPSI = dict(tinggi=26)


def gerak(p, t, u, o):
    k, j = p["ciri"]["w"] / 82, abs(sin(p["_t"] * 7))
    for i, q in enumerate((-1, 1)):
        x, y = p["tangan"][i]
        p["tangan"][i] = [lerp(x, q * (165 + 12 * j) * k, u), lerp(y, -120 - 26 * j, u)]
    p["posisi"][1] -= o["tinggi"] * j * u
