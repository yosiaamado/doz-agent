from engine.gambar import *

OPSI = dict(keadaan="pesta")
EMAS, EMAS2, MARUN, MARUN2 = "#E3B65A", "#B98A35", "#7A2B3C", "#5F2130"


def bunga(c, x, y, k, n=9, benih=1):
    """A cluster of roses, jasmine and leaves."""
    r = random.Random(benih)
    for i in range(n):
        a = i * 2.4
        d = 15 * k * math.sqrt(i)
        px, py = x + d * cos(a), y + d * sin(a) * .8
        if i % 3 == 0:
            for q in (-1, 1):
                line(c, [(px, py), (px + q * 30 * k, py + 14 * k)], "#4E8E5E", 12 * k)
    for i in range(n):
        a = i * 2.4
        d = 15 * k * math.sqrt(i)
        px, py = x + d * cos(a), y + d * sin(a) * .8
        w = ("#FFFFFF", "#F6B8C8", "#E58A9B")[r.randrange(3)]
        el(c, px, py, 19 * k, 18 * k, w)
        el(c, px, py, 10 * k, 9 * k, "#F3D9B0" if w == "#FFFFFF" else "#C9566B", .7)


def hiasan(c, terang=1.):
    """The backdrop: drapes, a carved golden screen with an arch, flowers, strings of lights. The floor is at y 830."""
    box(c, -600, -700, 3200, 1560, MARUN)
    for i in range(-5, 24):  # drapes
        box(c, i * 118, -700, 46, 1540, MARUN2, 0, .75)
        box(c, i * 118 + 52, -700, 14, 1540, "#94394C", 0, .6)
    # the golden screen
    for x, w, y in ((430, 330, -60), (1160, 330, -60), (650, 620, -210)):
        box(c, x + 8, y + 12, w, 850 - y, "#000000", 34, .2)
        box(c, x, y, w, 850 - y, EMAS2, 34)
        box(c, x + 16, y + 16, w - 32, 850 - y, "#F6E7C4", 24)
    for x0, x1, y0, n in ((466, 724, 0, 3), (1196, 1454, 0, 3), (690, 1230, -140, 6)):  # carving
        for i in range(n):
            for j in range(9):
                x, y = x0 + (i + .5) * (x1 - x0) / n, y0 + 40 + j * 96
                if y > 780:
                    continue
                for a in range(4):
                    b = a * pi / 2 + pi / 4
                    c.save()
                    c.translate(x + 17 * cos(b), y + 17 * sin(b))
                    c.rotate(b)
                    el(c, 0, 0, 17, 8, EMAS, .75)
                    c.restore()
                el(c, x, y, 6, 6, EMAS2)
    c.new_path()  # the arch in the middle
    c.move_to(740, 850)
    c.line_to(740, 190)
    c.curve_to(740, -100, 1180, -100, 1180, 190)
    c.line_to(1180, 850)
    c.close_path()
    col(c, "#A8485A")
    c.fill_preserve()
    garis(c, EMAS, 14)
    for i in range(6):
        box(c, 772 + i * 66, 60 + 40 * abs(i - 2.5), 26, 800, "#8E3949", 0, .5)
    for x, y, k, b in ((670, -190, 1.7, 2), (1250, -190, 1.7, 5), (960, -236, 1.9, 9), (440, -50, 1.4, 4), (1480, -50, 1.4, 7), (740, 20, 1.2, 3), (1180, 20, 1.2, 8)):
        bunga(c, x, y, k, 11, b)
    for x in (470, 1450):  # tall vases
        poly(c, [(x - 34, 640), (x + 34, 640), (x + 48, 850), (x - 48, 850)], EMAS2)
        poly(c, [(x - 24, 640), (x + 10, 640), (x + 14, 850), (x - 34, 850)], EMAS)
        bunga(c, x, 580, 2., 13, x)
    for j, (y, d) in enumerate(((-300, 120), (-360, 170))):  # strings of lights
        for i in range(33):
            u = (i % 11) / 10
            x = -340 + (i // 11) * 880 + u * 880
            yy = y + d * 4 * u * (1 - u)
            if terang > .5:
                glow(c, x, yy, 34, "#FFE9A8", .5)
            el(c, x, yy, 8, 8, "#FFF6CF" if terang > .5 else "#8E7A66")


def lapis(o):
    pesta = o["keadaan"] == "pesta"
    if o["keadaan"] not in ("pesta", "sepi"):
        raise ValueError(f"unknown keadaan {o['keadaan']!r}; use pesta or sepi")

    def ruang(c):
        hiasan(c, 1. if pesta else 0.)
        box(c, -600, 838, 3200, 1100, "#B9854F")  # stage floor and carpet
        for i in range(9):
            box(c, -600, 900 + i * 96, 3200, 4, "#9C6C3D", 0, .5)
        box(c, -600, 826, 3200, 18, EMAS2)
        poly(c, [(620, 844), (1300, 844), (1560, 1900), (360, 1900)], "#A83A48")
        for q, a, b in ((-1, 620, 360), (1, 1300, 1560)):
            poly(c, [(a, 844), (a + q * -14, 844), (b + q * -34, 1900), (b, 1900)], EMAS)
        # right wall with the double door of the hall
        box(c, 1640, -700, 1000, 1540, "#E9D8BC")
        box(c, 1640, 620, 1000, 218, "#C9A77C")
        box(c, 1624, -700, 18, 1540, EMAS2)
        box(c, 1770, 190, 380, 648, "#8E5836", 8)
        if pesta:
            for q in (0, 1):
                box(c, 1790 + q * 174, 210, 166, 628, "#A9714A", 4)
                box(c, 1812 + q * 174, 250, 122, 250, "#8E5836", 6)
                box(c, 1812 + q * 174, 540, 122, 250, "#8E5836", 6)
            for q in (-1, 1):
                el(c, 1960 + q * 26, 530, 10, 16, EMAS)
        else:  # open on the night outside
            box(c, 1790, 210, 340, 628, "#141B3D")
            for i in range(9):
                el(c, 1812 + (i * 71) % 300, 240 + (i * 53) % 230, 3, 3, "#FFF9EC", .8)
            box(c, 1790, 700, 340, 138, "#26305C")
            for q, x in ((-1, 1790), (1, 2130)):
                poly(c, [(x, 210), (x + q * 84, 186), (x + q * 84, 876), (x, 838)], "#A9714A")
                poly(c, [(x + q * 16, 250), (x + q * 68, 236), (x + q * 68, 540), (x + q * 16, 530)], "#8E5836")
        if pesta:
            glow(c, 960, 260, 760, "#FFE9A8", .35)
            return
        # after the party: guest chairs stacked, petals and cups on the floor, most lamps off
        for x, n in ((250, 6), (400, 5), (1700, 5)):
            for i in range(n):
                y = 1090 - i * 58
                box(c, x - 62, y - 150, 124, 120, "#C4515A", 18)
                box(c, x - 46, y - 136, 92, 92, "#A53F49", 12)
                box(c, x - 70, y - 30, 140, 26, "#E3B65A", 8)
            for q in (-1, 1):
                line(c, [(x + q * 58, 1070), (x + q * 62, 1176)], "#B98A35", 12)
        r = random.Random(3)
        for i in range(46):
            x, y = 420 + r.random() * 1080, 890 + r.random() * 560
            el(c, x, y, 11, 5, ("#F6B8C8", "#FFFFFF", "#E58A9B")[i % 3], .9)
        for x, y in ((560, 1010), (1392, 1130), (1240, 930)):
            poly(c, [(x - 26, y - 18), (x + 22, y - 12), (x + 22, y + 12), (x - 26, y + 18)], "#FFF9EC")
            el(c, x - 26, y, 7, 18, "#D8CDB8")
        box(c, -600, -700, 3200, 2600, "#1B1430", 0, .42)
        glow(c, 960, 420, 780, "#FFD9A0", .3)

    return [dict(gambar=ruang)]
