from engine.gambar import *

OPSI = dict(kuat=1)


def gambar(c, t, o):
    """Steam over a pot: a background never moves, so the pot of `pasar` needs this at [1620, 615]. Origin: where it rises from."""
    for i in range(4):
        u = (o["_t"] * .3 + i / 4) % 1
        el(c, -66 + i * 44 + 16 * sin(u * 6 + i), -10 - u * 180, 26 + 24 * u, 30 + 20 * u, "#FFFFFF", .5 * (1 - u) * min(1, u * 5) * o["kuat"])
