from engine.gambar import *

OPSI = dict(kulit="#CF9A6A")


def gambar(c, t, o):
    """Kitchen knife held in a fist, blade down to the left. Origin: the round hand of the character."""
    poly(c, [(-8, -10), (-122, 10), (-104, 32), (-8, 18)], "#D5DBE2")
    poly(c, [(-8, 10), (-108, 26), (-104, 32), (-8, 18)], "#A9B2BC")
    box(c, -10, -12, 62, 30, "#5A3525", 9)
    el(c, 6, 2, 27, 26, o["kulit"])
    for i in range(3):
        line(c, [(-10 + i * 13, -10), (-12 + i * 13, 14)], "#B07D50", 3)
