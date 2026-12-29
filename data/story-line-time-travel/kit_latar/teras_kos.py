from engine.gambar import *

OPSI = dict(celah=150)
PINTU = (1040, 250, 300, 612)


def lapis(o):
    g = o["celah"]

    def ruang(c):
        penuh(c, "#DCCB9F")
        # old plaster: damp, patches, a crack
        for x, y, a, b in ((520, 120, 190, 90), (700, 640, 120, 170), (1470, 420, 90, 210), (960, 40, 170, 60)):
            el(c, x, y, a, b, "#CDB988", .55)
        for x, y, w, h in ((560, 600, 150, 90), (1400, 700, 110, 70)):  # bricks showing
            el(c, x + w / 2, y + h / 2, w * .72, h * .82, "#EFE3C2")
            c.save()
            c.new_path()
            c.save()
            c.translate(x + w / 2, y + h / 2)
            c.scale(w * .6, h * .66)
            c.arc(0, 0, 1, 0, 2 * pi)
            c.restore()
            c.clip()
            box(c, x - 20, y - 20, w + 40, h + 40, "#D9A27C")
            for i in range(6):
                for j in range(5):
                    box(c, x - 60 + j * 56 + (i % 2) * 28, y - 12 + i * 24, 50, 19, "#B9603F", 3)
            c.restore()
        line(c, [(900, 230), (930, 300), (912, 360), (952, 430), (940, 500)], "#B39E6C", 5)
        line(c, [(930, 300), (966, 330)], "#B39E6C", 4)
        box(c, -600, 780, 3200, 84, "#A98F63")
        box(c, -600, 776, 3200, 8, "#8C7349")
        # floor: dull red tiles, one broken
        box(c, -600, 860, 3200, 1100, "#B5654A")
        for i in range(-6, 24):
            line(c, [(i * 130, 862), (i * 130 + (i * 130 - 960) * 1.2, 1900)], "#8E4934", 5, .7)
        for y in (924, 1010, 1130, 1290, 1500):
            box(c, -600, y, 3200, 5, "#8E4934", 0, .7)
        poly(c, [(905, 1016), (985, 1014), (1002, 1060), (960, 1088), (926, 1072), (912, 1046)], "#6E3A2B")
        line(c, [(960, 1088), (985, 1126)], "#6E3A2B", 5)
        # a bare bulb on a cable, right of the door
        line(c, [(1430, -700), (1430, 236)], "#4B4038", 5)
        box(c, 1417, 226, 26, 30, "#4B4038", 6)
        el(c, 1430, 276, 21, 25, "#FFF1C4")
        # a plant in a paint tin
        for i in range(7):
            a = pi + .25 + i * (pi - .5) / 6
            line(c, [(548, 812), (548 + 74 * cos(a), 770 + 84 * sin(a))], ("#5E8E4A", "#76A85C")[i % 2], 15)
        box(c, 508, 802, 80, 88, "#D9D9DE", 6)
        box(c, 508, 822, 80, 34, "#C4515A")
        # the door: green paint coming off, open by a hand's width
        x, y, w, h = PINTU
        box(c, x - 28, y - 28, w + 56, h + 28, "#6E4A34", 5)
        box(c, x, y, w, h, "#1F1A28")
        if g < w:
            a, b = x + g, w - g
            box(c, a, y, b, h, "#6F9A7C")
            box(c, a, y, 13, h, "#4F7459")
            for j in (38, 336):
                box(c, a + 32, y + j, b - 58, 236, "#5F876B", 6)
            for X, Y, r in ((a + 40, y + 552, 26), (a + b - 30, y + 230, 20), (a + 62, y + 300, 15), (a + b - 44, y + 596, 24)):
                el(c, X, Y, r, r * .7, "#A9713F")
            el(c, a + 30, y + 316, 12, 12, "#C98F2B")
            box(c, a + b / 2 - 30, y + 74, 74, 80, "#FFF9EC", 6)
            text(c, "7", a + b / 2 + 7, y + 134, 60, "#A8322C")
        # doormat, and a pair of flip-flops
        poly(c, [(x - 20, 874), (x + w + 20, 874), (x + w + 66, 936), (x - 66, 936)], "#7D6A55")
        poly(c, [(x + 8, 884), (x + w - 8, 884), (x + w + 22, 926), (x - 22, 926)], "#978268")
        for X, r in ((1236, -.08), (1300, .16)):
            c.save()
            c.translate(X, 978)
            c.rotate(r)
            el(c, 0, 7, 30, 18, "#000000", .2)
            box(c, -25, -36, 50, 78, "#3F7FBF", 24)
            box(c, -21, -36, 42, 70, "#F6F1E2", 21)
            line(c, [(-19, 6), (0, -20), (19, 6)], "#3F7FBF", 7)
            c.restore()

    return [dict(gambar=ruang)]
