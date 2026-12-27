from engine.gambar import *

OPSI = dict(tinggi=14)


def gerak(p, t, u, o):
    p["posisi"][1] -= abs(sin(p["_t"] * 9)) * o["tinggi"] * u
