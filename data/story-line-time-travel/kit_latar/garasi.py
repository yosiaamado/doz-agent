from engine.gambar import *

OPSI = dict(terbuka=False)


def lapis(o):
    def ruang(c):
        penuh(c, "#D8C7AE")
        for j in range(-14, 18):
            for i in range(-6, 20):
                if (i * 7 + j * 5) % 11 == 0:
                    box(c, i * 140 + (j % 2) * 70, j * 52, 132, 44, "#C9B596", 4)
        box(c, -600, 860, 3200, 1100, "#9C9A96")
        box(c, -600, 850, 3200, 14, "#7D7A76")
        el(c, 1330, 1000, 150, 26, "#7D7A76", .5)  # oil stain
        # roller door
        box(c, 560, 110, 800, 750, "#6B7284", 8)
        if o["terbuka"]:
            grad(c, 0, 200, 0, 860, [(0, "#8FD3EC"), (1, "#FFE9B8")])
            c.rectangle(584, 200, 752, 660)
            c.fill()
            box(c, 584, 760, 752, 100, "#57A96C")
            poly(c, [(820, 760), (880, 760), (960, 860), (700, 860)], "#C9A878")
            for i in range(2):
                box(c, 584, 134 + i * 34, 752, 28, "#B9BDC8", 4)
        else:
            for i in range(18):
                box(c, 584, 134 + i * 40, 752, 34, "#B9BDC8" if i % 2 else "#AEB3C0", 4)
            box(c, 910, 790, 100, 16, "#5B6275", 8)
        # shelves with boxes and tools
        for y in (330, 520, 710):
            box(c, 60, y, 400, 16, "#8E5836", 4)
        for x, y, w, h, k in ((80, 230, 120, 100, "#C9995E"), (220, 260, 90, 70, "#3F7FBF"), (330, 240, 110, 90, "#C9995E"),
                              (90, 430, 100, 90, "#D9534F"), (230, 440, 200, 80, "#C9995E"), (80, 610, 180, 100, "#C9995E"), (300, 630, 120, 80, "#57A96C")):
            box(c, x, y, w, h, k, 6)
            box(c, x + w / 2 - 8, y, 16, h, "#000000", 0, .12)
        box(c, 1450, 250, 400, 270, "#8E5836", 8)
        for i in range(4):
            x = 1500 + i * 88
            line(c, [(x, 300), (x, 440)], "#5B6275", 14)
            el(c, x, 300, 24, 24, ("#D9432F", "#B9BDC8", "#F0B429", "#B9BDC8")[i])
        # tyre stack
        for i in range(3):
            box(c, 1600, 780 - i * 62, 220, 60, "#2B2B36", 28)
            box(c, 1640, 804 - i * 62, 140, 10, "#4A4A58", 5)
        line(c, [(960, -700), (960, 20)], "#3A3F4E", 6)
        poly(c, [(900, 60), (1020, 60), (986, 14), (934, 14)], "#D9432F")
        glow(c, 960, 80, 640, "#FFE9A8", .4)

    return [dict(gambar=ruang)]
