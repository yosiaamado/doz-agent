from engine.gambar import *

OPSI = dict(siapa="dito")
_W = {"dito": ("#BFD8C8", "#AECBB9", "#5F8A74", "#8E6A4C", "#C4515A"),
      "sari": ("#E8D3DF", "#DFC5D3", "#9A6F8C", "#A98064", "#7D5A9B")}


def lapis(o):
    dinding, garisnya, bawah, lantai, aksen = _W[o["siapa"]]

    def ruang(c):
        penuh(c, dinding)
        for i in range(-6, 26):
            box(c, i * 120, -700, 46, 1480, garisnya)
        box(c, -600, 700, 3200, 150, bawah)
        box(c, -600, 692, 3200, 14, "#FFF9EC")
        box(c, -600, 846, 3200, 1100, lantai)
        for y in (900, 980, 1080, 1210, 1370):
            line(c, [(-600, y), (2600, y)], "#000000", 5, .1)
        # window, a bright morning
        box(c, 1180, 60, 320, 380, "#FFF9EC", 8)
        grad(c, 0, 76, 0, 424, [(0, "#8FD3EC"), (1, "#FFF0CF")])
        c.rectangle(1196, 76, 288, 348)
        c.fill()
        awan(c, 1250, 170, .7, 4)
        box(c, 1335, 70, 10, 360, "#FFF9EC")
        for x, q in ((1172, 1), (1508, -1)):
            poly(c, [(x, 56), (x + q * 74, 56), (x + q * 34, 446), (x, 446)], aksen, .85)
        if o["siapa"] == "dito":  # shelf with books, a football pennant without a name
            box(c, 640, 210, 320, 18, "#7A4B34", 4)
            r = random.Random(2)
            x = 656
            for i in range(9):
                w, h = r.randint(20, 32), r.randint(70, 112)
                box(c, x, 210 - h, w, h, ("#C4515A", "#3F7FBF", "#F0B429", "#2E8453")[i % 4], 3)
                x += w + 3
        else:  # plants on a shelf
            box(c, 640, 210, 320, 18, "#A98064", 4)
            for x in (700, 800, 900):
                for i in range(7):
                    a = pi + (i + .5) * pi / 7
                    line(c, [(x, 160), (x + 40 * cos(a), 150 + 56 * sin(a))], ("#3E8E57", "#57A96C")[i % 2], 15)
                poly(c, [(x - 26, 156), (x + 26, 156), (x + 19, 210), (x - 19, 210)], "#FFF9EC")

    return [dict(gambar=ruang)]
