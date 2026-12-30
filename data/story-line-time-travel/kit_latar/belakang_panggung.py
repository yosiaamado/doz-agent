from engine.gambar import *

OPSI = dict()


def lapis(o):
    def ruang(c):
        penuh(c, "#3B3358")
        for i in range(-6, 26):  # heavy curtain, its folds
            box(c, i * 118, -700, 54, 1530, "#443B66")
            box(c, i * 118 + 54, -700, 14, 1530, "#332B4D")
        box(c, -600, 826, 3200, 1100, "#5A4A54")
        for y in (880, 960, 1060, 1190, 1350):
            line(c, [(-600, y), (2600, y)], "#4C3E48", 5, .8)
        box(c, -600, 812, 3200, 18, "#2A233F")
        # light from the stage falls in on the left
        poly(c, [(300, -700), (470, -700), (560, 830), (300, 830)], "#FFE2A0", .22)
        # rail with lamps
        box(c, -600, 70, 3200, 16, "#23202F")
        for x in (620, 960, 1300):
            box(c, x - 9, 80, 18, 26, "#23202F")
            box(c, x - 34, 104, 68, 50, "#2F2B40", 10)
            box(c, x - 26, 144, 52, 14, "#FFF6CF", 6)
            glow(c, x, 170, 460, "#FFE9B8", .3)
        # crates and a coil of cable
        for x, y, w, h in ((1480, 690, 230, 150), (1520, 560, 170, 130), (300, 700, 210, 140)):
            box(c, x, y, w, h, "#2F3445", 10)
            for q in (0, 1):
                box(c, x + q * (w - 22), y, 22, h, "#6B7284", 6)
            box(c, x + w / 2 - 26, y + h / 2 - 8, 52, 16, "#8A93A5", 8)
        for r in (70, 52, 34):
            c.new_path()
            c.save()
            c.translate(1400, 868)
            c.scale(1, .32)
            c.arc(0, 0, r, 0, 2 * pi)
            c.restore()
            garis(c, "#23202F", 9)

    return [dict(gambar=ruang)]
