from engine.gambar import *

OPSI = dict(naik=False, warna="#8E5836", kursi="#2F8078", gelap="#27665F")


def _kursi(c, x, q, o):
    """Side view: seat 84 above the floor, the back away from the table."""
    for a in (-34, 34):
        line(c, [(x + a, -92), (x + a * 1.2, -4)], "#5A3525", 11)
    box(c, x - 48, -110, 96, 22, o["kursi"], 9)
    line(c, [(x + q * 40, -106), (x + q * 54, -236)], o["gelap"], 14)
    box(c, x + q * 54 - 11, -250, 22, 92, o["kursi"], 10)


def gambar(c, t, o):
    """A small shop table with two empty chairs. Origin: the floor under its middle; 470 wide, 250 high. `naik`: the chairs stand on it upside down."""
    el(c, 0, 0, 150 if o["naik"] else 250, 16, "#000000", .15)
    if not o["naik"]:
        for q in (-1, 1):
            _kursi(c, q * 176, q, o)
    line(c, [(0, -160), (0, -8)], "#5A3525", 20)
    box(c, -62, -14, 124, 16, "#5A3525", 7)
    box(c, -128, -178, 256, 26, o["warna"], 12)
    if o["naik"]:
        for q in (-1, 1):
            x = q * 58
            box(c, x - 46, -200, 92, 22, o["kursi"], 9)
            for a in (-32, 32):
                line(c, [(x + a, -202), (x + a * 1.15, -292)], "#5A3525", 10)
            line(c, [(x + q * 40, -188), (x + q * 82, -92)], o["gelap"], 13)
