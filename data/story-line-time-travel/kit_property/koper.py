from engine.gambar import *

OPSI = dict(buka=0, jari="", warna="#6B4030", gelap="#4F2D22", isi=True)


def _bundel(c, x, y, w=62, h=30):
    box(c, x, y, w, h, "#D9534F", 4)
    box(c, x, y + h - 8, w, 8, "#B23A38", 3)
    box(c, x + w * .36, y, w * .28, h, "#FFF3DB")


def gambar(c, t, o):
    """Leather briefcase, 340 x 230. Closed: origin is the middle of its body. `buka` lifts the lid behind it and shows the money."""
    a, b, g = o["warna"], o["gelap"], o["buka"]
    el(c, 0, 122, 178, 13, "#000000", .16)
    if g > 0:
        h = 214 * g
        box(c, -170, -42 - h, 340, h + 30, b, 16)
        box(c, -154, -28 - h, 308, h + 10, "#C9A26B", 10)
        if g > .6:
            box(c, -110, -h + 8, 220, 60, "#B98F5C", 8)
        if o["isi"]:
            for r in range(3):
                for i in range(5):
                    _bundel(c, -158 + i * 64, -76 * g + r * 26 - 6)
        box(c, -170, -14, 340, 130, a, 16)
        box(c, -170, -14, 340, 16, b, 8)
        box(c, -170, 86, 340, 30, b, 14, .5)
        for q in (-1, 1):
            box(c, q * 104 - 17, -4, 34, 26, "#F0B429", 5)
    else:
        c.new_path()
        c.move_to(-46, -114)
        c.curve_to(-46, -158, 46, -158, 46, -114)
        garis(c, b, 17)
        box(c, -170, -114, 340, 230, a, 24)
        box(c, -170, 74, 340, 42, b, 22, .5)
        box(c, -170, -30, 340, 9, b)
        el(c, -104, -86, 40, 9, "#FFFFFF", .22)
        for q in (-1, 1):
            box(c, q * 104 - 17, -46, 34, 44, "#F0B429", 6)
            box(c, q * 104 - 8, -28, 16, 9, "#A9741F", 3)
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 184, 6 + i * 25), (q * (146 - (i % 3 == 1) * 7), 3 + i * 25)], o["jari"], 24)
