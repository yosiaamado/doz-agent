from engine.gambar import *

OPSI = dict(kuat=.05, laju=1.7)


def gerak(p, t, u, o):
    p["miring"] += o["kuat"] * sin(p["_t"] * o["laju"]) * u
