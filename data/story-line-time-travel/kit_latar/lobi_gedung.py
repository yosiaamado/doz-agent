from engine.gambar import *

OPSI = dict(lantai=0, papan=False)


def _tanaman(c, x, y):
    for i in range(9):
        a = pi + i * pi / 8
        line(c, [(x, y - 150), (x + 60 * cos(a), y - 230 + 80 * sin(a)), (x + 104 * cos(a), y - 205 + 118 * sin(a))], ("#3E8E57", "#57A96C")[i % 2], 24)
    poly(c, [(x - 56, y - 160), (x + 56, y - 160), (x + 42, y), (x - 42, y)], "#FFF9EC")
    poly(c, [(x + 14, y - 160), (x + 56, y - 160), (x + 42, y), (x + 10, y)], "#DCCFB6")


def lapis(o):
    atas = int(o["lantai"]) > 0

    def ruang(c):
        dinding, bawah, tua = ("#F2E3C6", "#E2C89C", "#C9A97A") if atas else ("#D5E4DE", "#A9C9C0", "#7FA9A0")
        penuh(c, dinding)
        box(c, -600, -700, 3200, 330, "#FFF9EC")  # ceiling with lamps
        box(c, -600, -372, 3200, 14, tua)
        for x in (200, 700, 1200, 1700):
            box(c, x - 110, -410, 220, 26, "#FFF1B8", 13)
        box(c, -600, 800, 3200, 270, bawah)
        box(c, -600, 794, 3200, 12, tua)
        for i in range(-3, 14):
            box(c, i * 200, 830, 170, 210, tua, 10, .22)
        lantai, garis_ = ("#C99A6A", "#B5875A") if atas else ("#D9CBB4", "#C6B698")
        box(c, -600, 1070, 3200, 900, lantai)
        box(c, -600, 1056, 3200, 16, tua)
        for i in range(-5, 18):
            line(c, [(960 + (i * 200 - 960) * 1.0, 1074), (960 + (i * 200 - 960) * 1.9, 1900)], garis_, 5)
        for y in (1150, 1270, 1450, 1700):
            box(c, -600, y, 3200, 5, garis_)
        box(c, 770, 318, 380, 752, "#7F8798", 8)  # frame of the lift: the doors are the property pintu_lift_luar
        box(c, 784, 332, 352, 738, "#A9B1C0", 6)
        box(c, 800, 348, 320, 722, "#2B2636")
        box(c, 1166, 690, 46, 96, "#7F8798", 10)  # call button
        el(c, 1189, 720, 12, 12, "#FFD84D")
        el(c, 1189, 756, 12, 12, "#FFF9EC")
        if atas:
            if o["papan"]:
                box(c, 1290, 60, 330, 210, "#7A4B34", 16)
                text(c, "KOPI", 1455, 154, 84, "#FFD84D")
                text(c, "KENALAN", 1455, 230, 60, "#FFF9EC")
            _tanaman(c, 640, 1096)
            _tanaman(c, 1600, 1096)
        else:
            if o["papan"]:
                box(c, 1320, 96, 470, 270, "#2B4A55", 14)  # who is on which floor
            for i, (a, b) in enumerate((("10", "KOPI KENALAN"), ("7", "KLINIK GIGI"), ("3", "NOTARIS")) if o["papan"] else ()):
                y = 166 + i * 74
                text(c, a, 1376, y, 46, "#FFD84D")
                text(c, b, 1420, y, 40, "#FFF9EC", rata="l")
            _tanaman(c, 1900, 1096)
        for x in (400, 960, 1560):
            glow(c, x, -330, 640, "#FFF3C4", .28)

    return [dict(gambar=ruang)]
