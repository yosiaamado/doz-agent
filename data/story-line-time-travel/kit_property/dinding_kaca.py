from engine.gambar import *

OPSI = dict(lebar=1100, tinggi=620, petak=3)


def gambar(c, t, o):
    """Glass office partition with a frame. Origin: the floor under its middle."""
    w, h, n = o["lebar"], o["tinggi"], int(o["petak"])
    box(c, -w / 2, -h, w, h, "#CFE8F0", 0, .2)
    for i in range(n):
        x = -w / 2 + i * w / n
        poly(c, [(x + 60, -h), (x + 110, -h), (x + 40, 0), (x, 0), (x, -h * .1)], "#FFFFFF", .16)
    for i in range(n + 1):
        box(c, -w / 2 + i * w / n - 7, -h, 14, h, "#E9E2D3")
    box(c, -w / 2 - 7, -h - 8, w + 14, 18, "#E9E2D3", 4)
    box(c, -w / 2 - 7, -20, w + 14, 22, "#CFC6B2", 4)
