from engine.gambar import *

OPSI = dict(waktu="pagi")


def lapis(o):
    siang = o["waktu"] == "siang"

    def ruang(c):
        penuh(c, "#FCE9D2")
        box(c, -600, 560, 3200, 340, "#BFE0DA")
        box(c, -600, 552, 3200, 14, "#8FC1B8")
        box(c, -600, 880, 3200, 1100, "#E6D8C3")
        box(c, -600, 872, 3200, 18, "#8FC1B8")
        for i in range(-6, 24):
            line(c, [(i * 150, 892), (i * 150 + (i * 150 - 960) * 1.15, 1900)], "#D3C2A8", 5)
        for y in (950, 1050, 1190, 1380):
            line(c, [(-600, y), (2600, y)], "#D3C2A8", 5)
        box(c, 1010, 60, 420, 400, "#FFFFFF", 10)  # window: morning sun, or blue day
        grad(c, 0, 76, 0, 444, [(0, "#9AD4EE"), (1, "#DDF2F8")] if siang else [(0, "#FFD98A"), (1, "#FFF6CF")])
        c.rectangle(1026, 76, 388, 368)
        c.fill()
        el(c, 1300, 190, 56, 56, "#FFFFFF", .9)
        box(c, 1212, 70, 14, 380, "#FFFFFF")
        for x, w in ((470, 150), (640, 130)):  # curtain between the beds
            box(c, x - 160, -40, w, 900, "#8FC7D8", 30)
            for i in range(3):
                line(c, [(x - 130 + i * 42, -20), (x - 130 + i * 42, 840)], "#6FA8BC", 6, .7)
        box(c, 240, -56, 420, 18, "#A9B4BC", 8)
        poly(c, [(1040, 460), (1410, 460), (1010, 1400), (420, 1400)], "#FFF1B8", .3)

    return [dict(gambar=ruang)]
