from engine.gambar import *

OPSI = dict(x=0, y=8, laju_x=1, laju_y=2)


def gerak(p, t, u, o):
    p["posisi"][0] += o["x"] * sin(p["_t"] * o["laju_x"]) * u
    p["posisi"][1] += o["y"] * sin(p["_t"] * o["laju_y"]) * u
