from engine.gambar import *

OPSI = dict(warna="#5B7FB8", gelap="#486797", lebar=520, bagian="semua")


def gambar(c, t, o):
    """A sofa from the front. Origin: the seat where a hip goes; the floor is 226 lower."""
    w, a, b = o["lebar"], o["warna"], o["gelap"]
    el(c, 0, 226, w * .56, 16, "#000000", .18)
    for q in (-1, 1):
        box(c, q * (w / 2 - 34) - 12, 190, 24, 36, "#5E3828", 4)
    box(c, -w / 2, -236, w, 330, b, 54)
    for q in (-1, 1):
        box(c, q * w * .235 - w * .22, -214, w * .44, 226, a, 40)
    box(c, -w / 2 + 20, 8, w - 40, 92, a, 26)
    box(c, -w / 2 + 14, 92, w - 28, 106, b, 18)
    for q in (-1, 1):
        box(c, q * (w / 2 + 6) - 46, -66, 92, 262, a, 38)
        box(c, q * (w / 2 + 6) - 46, 120, 92, 76, b, 20)
