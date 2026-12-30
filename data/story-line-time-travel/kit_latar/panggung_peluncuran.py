from engine.gambar import *

OPSI = dict(layar="", warna="#E8743B", penonton=True)


def lapis(o):
    def panggung(c):
        penuh(c, "#15162B")
        for x, a, w in ((200, .35, "#6FE3FF"), (640, .12, "#8A5BFF"), (1280, -.12, "#8A5BFF"), (1720, -.35, "#6FE3FF")):
            poly(c, [(x - 20, -300), (x + 20, -300), (x + a * 1400 + 190, 900), (x + a * 1400 - 190, 900)], w, .13)
        glow(c, 960, 350, 950, o["warna"], .4)
        box(c, 410, 60, 1100, 540, "#2B2E4A", 18)
        box(c, 428, 78, 1064, 504, o["warna"], 8)
        if o["layar"]:
            baris = str(o["layar"]).split("\n")
            uk = min(150, *(150 * 940 / max(1, lebar_teks(c, s, 150)) for s in baris), 420 / len(baris) / 1.2)
            for i, s in enumerate(baris):
                text(c, s, 960, 330 + uk * .35 + (i - (len(baris) - 1) / 2) * uk * 1.2, uk, "#FFF9EC")
        poly(c, [(150, 760), (1770, 760), (2100, 930), (-180, 930)], "#3A3E63")
        poly(c, [(-180, 930), (2100, 930), (2100, 975), (-180, 975)], "#252845")
        for i in range(19):
            el(c, -120 + i * 120, 952, 8, 8, "#FFE08A")

    def penonton(c):
        r = random.Random(7)
        box(c, -600, 1090, 3200, 900, "#0C0D1C")
        if not o["penonton"]:  # everybody has gone home: the backs of empty rows
            for i in range(-6, 26):
                box(c, i * 104 - 42, 1062, 84, 60, "#0C0D1C", 14)
            return
        for i in range(-6, 26):
            x, y = i * 104 + r.random() * 30, 1070 + r.random() * 26
            el(c, x, y, 40, 42, "#0C0D1C")
            box(c, x - 60, y + 34, 120, 200, "#0C0D1C", 40)
            if i % 5 == 2:
                line(c, [(x + 44, y + 60), (x + 58, y - 40)], "#0C0D1C", 22)
                box(c, x + 40, y - 86, 36, 56, "#BFE6FF", 5)

    return [dict(gambar=panggung), dict(gambar=penonton, paralaks=1.15)]
