from engine.gambar import *

OPSI = dict(buka=0)


def gambar(c, t, o):
    for q in (-1, 1):
        x = (-320 if q < 0 else 0) + q * 322 * o["buka"]
        box(c, x, -1004, 320, 1010, "#CDBFA8")
        box(c, x + 34, -950, 252, 880, "#D8CCB8", 8)
        box(c, x + 34, -950, 14, 880, "#C0B097", 6)
        box(c, x + (312 if q < 0 else 0), -1004, 8, 1010, "#8F8069")
