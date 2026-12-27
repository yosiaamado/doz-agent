from engine.gambar import *

OPSI = {}


def gambar(c, t, o):
    box(c, -60, 0, 120, 150, "#CFEAF0", 18, .75)
    for i in range(6):
        el(c, -30 + (i % 2) * 56, 45 + (i // 2) * 36, 30, 20, "#F6E3B4")
    box(c, -68, -16, 136, 28, "#D9432F", 10)
