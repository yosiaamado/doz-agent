from engine.gambar import *

OPSI = dict(kuat=1)


def gerak(p, t, u, o):
    w, g = p["ciri"]["w"], sin(p["_t"] * 16) * u * o["kuat"]
    for i, q in enumerate((-1, 1)):
        x, y = p["tangan"][i]
        p["tangan"][i] = [lerp(x, q * w * 1.16, u) + 5 * g * (1 if q < 0 else -1), lerp(y, -42, u)]
    p["miring"] += .05 * g
    p["tangan_depan"] = p["tangan_depan"] or u > .05
