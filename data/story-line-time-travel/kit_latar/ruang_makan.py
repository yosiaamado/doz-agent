from engine.gambar import *

OPSI = dict()


def lapis(o):
    def ruang(c):
        penuh(c, "#F0B98A")
        for i in range(-6, 26):  # wallpaper stripes
            box(c, i * 104, -700, 40, 1560, "#EDB07D")
        box(c, -600, 640, 3200, 230, "#B8654A")
        box(c, -600, 630, 3200, 16, "#8E4636")
        box(c, -600, 860, 3200, 1100, "#8A5140")
        for y in (900, 970, 1070, 1210, 1400):
            line(c, [(-600, y), (2600, y)], "#74402F", 5, .7)
        # window, night outside
        box(c, 470, 90, 300, 330, "#8E4636", 8)
        grad(c, 0, 106, 0, 404, [(0, "#1B2350"), (1, "#4A3F78")])
        c.rectangle(486, 106, 268, 298)
        c.fill()
        r = random.Random(4)
        for i in range(5):
            h = 70 + r.random() * 120
            box(c, 486 + i * 54, 404 - h, 50, h, "#141B3E")
            for b in range(int(h / 34)):
                box(c, 498 + i * 54 + 18 * (b % 2), 412 - h + b * 34, 9, 13, "#F5C35B", 2)
        box(c, 614, 100, 10, 310, "#8E4636")
        for x, q in ((478, 1), (762, -1)):
            poly(c, [(x, 96), (x + q * 70, 96), (x + q * 30, 412), (x, 412)], "#FFE3B8")
        # family pictures
        for x, y, w, h, a in ((1130, 150, 120, 150, "#CDE3EE"), (1280, 110, 150, 110, "#DCEFD6"), (1280, 246, 150, 110, "#F6D7DE")):
            box(c, x - 9, y - 9, w + 18, h + 18, "#7A3E30", 5)
            box(c, x, y, w, h, a)
            for q in (-1, 1):
                el(c, x + w / 2 + q * w * .17, y + h * .5, w * .13, w * .14, "#D99A68")
                box(c, x + w / 2 + q * w * .17 - w * .15, y + h * .66, w * .3, h * .34, "#57A96C" if q > 0 else "#C46A86", 8)
        # the lamp over the table
        line(c, [(960, -700), (960, 40)], "#3A2A2A", 6)
        poly(c, [(900, 40), (1020, 40), (1070, 120), (850, 120)], "#D9432F")
        el(c, 960, 124, 40, 16, "#FFF6CF")
        glow(c, 960, 170, 760, "#FFE2A0", .6)

    return [dict(gambar=ruang)]
