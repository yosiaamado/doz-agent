from engine.gambar import *

OPSI = dict(warna="#5B7FB8", lebar=640)


def gambar(c, t, o):
    """A single bed seen from its long side, to sit on. Origin: the hip of whoever sits on its edge; the floor is 226 lower."""
    w = o["lebar"]
    el(c, 0, 226, w * .54, 15, "#000000", .16)
    for q in (-1, 1):
        box(c, q * (w / 2 - 30) - 14, 90, 28, 134, "#7A4B34", 6)
    box(c, w / 2 - 190, -92, 170, 86, "#FFFFFF", 36)
    box(c, w / 2 - 176, -28, 142, 20, "#DCE6F2", 10)
    box(c, -w / 2, -22, w, 92, o["warna"], 26)
    for i in range(1, 9):
        x = -w / 2 + i * w / 9
        line(c, [(x, -14), (x, 60)], "#FFFFFF", 6, .22)
    box(c, -w / 2, 62, w, 40, "#8E5836", 10)
