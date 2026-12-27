from engine.gambar import *

OPSI = dict(jari=800, warna="#FFE9A8", kuat=.3)


def gambar(c, t, o):
    glow(c, 0, 0, o["jari"], o["warna"], o["kuat"])
