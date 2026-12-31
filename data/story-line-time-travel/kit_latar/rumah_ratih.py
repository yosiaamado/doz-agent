from engine.gambar import *

OPSI = dict(waktu="siang")


def lapis(o):
    def langit(c):
        grad(c, 0, -250, 0, 760, [(0, "#5FBBE0"), (1, "#FFF3D8")])
        penuh(c)
        for x, y in ((520, -120), (1270, -190), (1720, 60), (160, 90)):
            awan(c, x, y, 1.2, 4)
        for i in range(12):  # neighbours' roofs and trees
            x = -540 + i * 270
            el(c, x + 120, 420, 110, 90, ("#6FB06A", "#5C9F5E")[i % 2])
            poly(c, [(x - 120, 480), (x, 380), (x + 120, 480)], ("#C98A6A", "#B8785A")[i % 2])
            box(c, x - 100, 478, 200, 400, ("#EADFC8", "#DCE4DC")[i % 2])

    def rumah(c):
        # the house: cream wall, green door, one window with a flower box
        box(c, 480, 300, 900, 560, "#FBEBC8")
        box(c, 480, 780, 900, 80, "#C9836A")
        poly(c, [(410, 312), (560, 90), (1300, 90), (1450, 312)], "#C9603C")
        for i in range(5):
            y = 128 + i * 40
            line(c, [(560 - (i + 1) * 26, y), (1300 + (i + 1) * 26, y)], "#A84A2C", 6, .6)
        box(c, 400, 300, 1060, 22, "#8E3F27", 8)
        box(c, 852, 440, 196, 424, "#FFFFFF", 8)
        box(c, 868, 456, 164, 408, "#3E8577", 6)
        for y in (480, 660):
            box(c, 890, y, 120, 150, "#347065", 6)
        el(c, 1012, 660, 9, 9, "#F0B429")
        for x in (560, 1110):
            box(c, x, 420, 220, 220, "#FFFFFF", 8)
            box(c, x + 14, 434, 192, 192, "#A9D5DE", 4)
            poly(c, [(x + 14, 434), (x + 90, 434), (x + 14, 580)], "#F0A58F", .9)
            poly(c, [(x + 206, 434), (x + 130, 434), (x + 206, 580)], "#F0A58F", .9)
            line(c, [(x + 110, 434), (x + 110, 626)], "#FFFFFF", 9)
            box(c, x - 14, 640, 248, 40, "#A5603A", 8)
            for i in range(8):
                el(c, x + 8 + i * 29, 634 - (i % 2) * 10, 17, 15, "#4E9444")
                el(c, x + 8 + i * 29, 622 - (i % 2) * 10, 8, 8, ("#E8604C", "#FFD84D", "#F58FB0")[i % 3])
        # garden, path to the gate, trees at the sides
        box(c, -700, 850, 3400, 260, "#7DBB62")
        poly(c, [(860, 862), (1040, 862), (960, 1110), (560, 1110)], "#E4D2AC")
        for i in range(46):
            x, y = -660 + (i * 397) % 3300, 880 + (i * 113) % 210
            if not 560 < x < 1010:
                line(c, [(x - 7, y - 13), (x, y), (x + 7, y - 13)], "#5FA048", 5)
        for x, k in ((330, 1.0), (1560, 1.15)):
            box(c, x - 16, 560, 32, 330, "#8A5E3C", 8)
            for a, b, r in ((0, 480, 130), (-90, 540, 92), (92, 535, 96), (10, 390, 96)):
                el(c, x + a * k, b, r * k, r * .82 * k, ("#4E9444", "#5BA352")[int(abs(a) > 50)])
        # pavement and street
        box(c, -700, 1104, 3400, 150, "#D9D2C6")
        box(c, -700, 1104, 3400, 10, "#B9B1A3")
        for i in range(22):
            line(c, [(-680 + i * 160, 1114), (-710 + i * 160, 1240)], "#C4BCAE", 5)
        box(c, -700, 1240, 3400, 26, "#A79F92")
        box(c, -700, 1266, 3400, 900, "#5B6070")
        for i in range(12):
            box(c, -640 + i * 300, 1420, 160, 16, "#E8E3D4", 6)

    return [dict(gambar=langit, paralaks=.4), dict(gambar=rumah)]
