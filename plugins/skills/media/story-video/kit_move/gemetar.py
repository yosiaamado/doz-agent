from engine.gambar import *

OPSI = dict(kuat=3)


def gerak(p, t, u, o):
    p["kepala"][1] += o["kuat"] * sin(p["_t"] * 30) * u
