from engine.gambar import *

OPSI = dict(kuat=9, laju=5)


def gerak(p, t, u, o):
    p["kepala"][1] += o["kuat"] * abs(sin(p["_t"] * o["laju"])) * u
