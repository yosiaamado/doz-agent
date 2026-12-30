from engine.gambar import *

OPSI = dict(papan="")


def lapis(o):
    def langit(c):
        grad(c, 0, -200, 0, 800, [(0, "#5FBBE0"), (1, "#FFF0CF")])
        penuh(c)
        el(c, 1420, 60, 74, 74, "#FFF6CF")
        for x, y in ((420, 40), (1080, -90), (1700, 170)):
            awan(c, x, y, 1.3, 4)

    def gedung(c):
        r = random.Random(13)
        for i in range(20):
            x, h = -480 + i * 150, 190 + r.random() * 300
            box(c, x, 800 - h, 134, 900, ("#A9C9D6", "#BFD8E0")[i % 2], 6)
            for k in range(int(h / 44)):
                for q in range(3):
                    if r.random() < .7:
                        box(c, x + 18 + q * 36, 820 - h + k * 44, 22, 22, "#E6F2F4", 3, .8)

    def taman(c):
        for i in range(19):  # hedge
            el(c, -500 + i * 170, 790, 120, 62, ("#458C58", "#3E8E57")[i % 2])
        box(c, -600, 800, 3200, 1200, "#8CC56B")
        for i in range(60):
            x, y = -560 + (i * 397) % 3100, 840 + (i * 211) % 900
            line(c, [(x - 8, y - 14), (x, y), (x + 8, y - 14)], "#6FAF55", 5)
        c.new_path()  # path
        c.move_to(-600, 1010)
        c.curve_to(300, 960, 1500, 960, 2600, 1010)
        c.line_to(2600, 1230)
        c.curve_to(1500, 1290, 300, 1290, -600, 1230)
        c.close_path()
        col(c, "#E9D3A2")
        c.fill()
        for x in (180, 1740):
            box(c, x - 8, 470, 16, 370, "#3A3F4E", 6)
            el(c, x, 460, 34, 34, "#FFF6CF")
        if o["papan"]:
            for q in (-1, 1):
                box(c, 960 + q * 170 - 9, 640, 18, 190, "#7A4B34")
            box(c, 720, 560, 480, 130, "#2E8453", 18)
            text(c, str(o["papan"]), 960, 652, min(80, 80 * 420 / lebar_teks(c, str(o["papan"]), 80)), "#FFF9EC")

    return [dict(gambar=langit, paralaks=.3), dict(gambar=gedung, paralaks=.6), dict(gambar=taman)]
