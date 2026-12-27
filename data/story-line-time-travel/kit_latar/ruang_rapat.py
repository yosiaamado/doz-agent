from engine.gambar import *

OPSI = dict(layar="")


def lapis(o):
    def luar(c):
        grad(c, 0, 0, 0, 800, [(0, "#8FC7D8"), (1, "#E8F4EE")])
        penuh(c)
        for i in range(24):
            h = 100 + (i * 83) % 330
            box(c, -500 + i * 128, 640 - h, 116, 900, ("#9DB9C6", "#B1CAD4")[i % 2])

    def ruang(c):
        box(c, -600, -700, 3200, 780, "#4A5268")
        for i in range(-3, 13):
            box(c, i * 260 - 7, 80, 14, 600, "#3A4156")
        box(c, -600, 620, 3200, 260, "#4A5268")
        box(c, -600, 612, 3200, 14, "#6B7284")
        box(c, -600, 870, 3200, 1100, "#7A5A48")
        box(c, 560, 130, 800, 430, "#23283A", 14)
        box(c, 578, 148, 764, 394, "#FBFCFF", 4)
        if o["layar"]:
            baris = str(o["layar"]).split("\n")
            uk = min(84, *(84 * 700 / max(1, lebar_teks(c, s, 84)) for s in baris), 330 / len(baris) / 1.2)
            for i, s in enumerate(baris):
                text(c, s, 960, 345 + uk * .35 + (i - (len(baris) - 1) / 2) * uk * 1.2, uk, "#2B3450")
        for x in (300, 960, 1620):
            box(c, x - 150, 10, 300, 20, "#FFF6CF", 10)
            glow(c, x, 30, 420, "#FFF3C4", .25)

    return [dict(gambar=luar, paralaks=.4), dict(gambar=ruang)]
