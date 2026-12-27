from engine.gambar import *

OPSI = {}
CERMIN = (612, 102, 696, 756, 34)  # clip a character to this to make it a reflection


def ruang(c):
    penuh(c, "#E9C9A0")
    for i in range(-4, 16):
        for j in range(-5, 12):
            box(c, i * 170 + 3, j * 170 + 3, 164, 164, "#F2DBBB" if (i + j) % 2 else "#EBCFA8", 6)
    box(c, 560, 50, 800, 860, "#8E5836", 60)
    box(c, 592, 82, 736, 796, "#A9714A", 46)
    c.save()
    rr(c, *CERMIN)
    c.clip()
    box(c, 612, 102, 696, 756, "#F3D9A4")
    box(c, 1080, 102, 180, 560, "#A9714A", 4)
    box(c, 1100, 130, 140, 532, "#C08A5C", 4)
    el(c, 1112, 420, 10, 10, "#F0B429")
    c.restore()
    box(c, 480, 930, 960, 40, "#FFF7E6", 10)
    box(c, 480, 960, 960, 1000, "#D8C3A0")


def lapis(o):
    return [dict(gambar=ruang)]
