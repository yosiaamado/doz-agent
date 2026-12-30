from engine.gambar import *

OPSI = dict(nama="PABRIK MASKER")


def lapis(o):
    def luar(c):
        grad(c, 0, -300, 0, 860, [(0, "#8FD3EC"), (1, "#FFF0CF")])
        penuh(c)
        for x, y in ((420, -120), (1200, -190), (1650, -60)):
            awan(c, x, y, 1.2, 4)

    def depan(c):
        for x in (560, 700):  # chimneys, clean
            box(c, x, -120, 70, 300, "#C9D3DA")
            box(c, x, -120, 70, 26, "#D9534F")
        poly(c, [(300, 150)] + [q for i in range(6) for q in ((300 + i * 230, 40), (300 + (i + 1) * 230, 150))] + [(1680, 860), (300, 860)], "#E9EEF0")
        box(c, 300, 150, 1380, 710, "#F6F3EA")
        box(c, 300, 150, 1380, 20, "#3FA6A0")
        box(c, 500, 190, 920, 130, "#3FA6A0", 16)
        text(c, str(o["nama"]), 960, 288, min(98, 98 * 860 / lebar_teks(c, str(o["nama"]), 98)), "#FFF9EC")
        box(c, 590, 380, 740, 480, "#4A5566", 8)  # the loading door
        box(c, 606, 396, 708, 464, "#333C4A")
        for x in (360, 1400):
            box(c, x, 420, 170, 150, "#8FC7D8", 8)
            box(c, x + 80, 420, 10, 150, "#FFF9EC")
        box(c, -600, 860, 3200, 1100, "#C9C2B2")
        box(c, -600, 850, 3200, 16, "#A8A298")
        for i in range(-2, 9):
            box(c, i * 330, 1230, 190, 16, "#FFF9EC", 4, .7)

    return [dict(gambar=luar, paralaks=.5), dict(gambar=depan)]
