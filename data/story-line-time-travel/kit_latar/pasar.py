from engine.gambar import *

OPSI = dict(nama="SOP MBAH", ramai=True)


def _lapak(c, x, a, b, isi):
    """A stall further back: a striped canvas and heaps of goods."""
    box(c, x - 6, 250, 12, 630, "#8E6A4C")
    box(c, x + 394, 250, 12, 630, "#8E6A4C")
    box(c, x, 640, 400, 240, "#A97B52")
    for i in range(8):
        box(c, x + 6 + i * 49, 700, 40, 180, "#9A6C45")
    for i, (h, g) in enumerate(isi):
        X = x + 68 + i * 132
        for r, n in ((0, 4), (1, 3), (2, 2)):
            for j in range(n):
                el(c, X + (j - (n - 1) / 2) * 30, 628 - r * 24, 18, 17, h if (j + r) % 2 else g)
        box(c, X - 64, 634, 128, 26, "#C99763", 6)
    for i in range(8):
        poly(c, [(x - 30 + i * 57.5, 220), (x + 27.5 + i * 57.5, 220), (x + 27.5 + i * 57.5, 316), (x - 30 + i * 57.5, 316)], a if i % 2 else b)
        c.new_path()
        c.arc(x - 1.25 + i * 57.5, 316, 28.75, 0, pi)
        col(c, a if i % 2 else b)
        c.fill()


def lapis(o):
    def ruang(c):
        penuh(c, "#CDEAF2")
        for x, y, r in ((420, -90, 90), (520, -110, 120), (1300, -40, 100), (1420, -70, 120)):
            el(c, x, y, r * 1.5, r * .6, "#FFFFFF", .85)
        box(c, -600, 420, 3200, 460, "#E9D9B6")
        for i in range(-3, 13):  # roofs of the shops behind the market
            poly(c, [(i * 220 - 10, 420), (i * 220 + 100, 330), (i * 220 + 210, 420)], ("#C4705A", "#B0604D")[i % 2])
        for i in range(-6, 26):
            box(c, i * 110 + 20, 470, 60, 70, "#C9B78F", 5)
        A = (("#D9432F", "#B8321F"), ("#5FA85A", "#458A46"), ("#F0B94F", "#D69E38"))
        B = (("#8E5AA0", "#734685"), ("#E8843B", "#C96A26"), ("#7DBB5A", "#5F9A44"))
        _lapak(c, -120, "#3F8FBF", "#FFFDF6", A)
        _lapak(c, 400, "#D9574A", "#FFFDF6", B)
        _lapak(c, 1700, "#3F8FBF", "#FFFDF6", A)
        box(c, -600, 880, 3200, 1100, "#BDB2A2")
        for y in (960, 1070, 1210, 1390):
            line(c, [(-600, y), (2600, y)], "#A99D8B", 4)
        for x, y, w in ((560, 1010, 90), (1010, 1290, 120), (760, 1240, 60)):
            el(c, x, y, w, 12, "#A99D8B", .7)
        # her own stall: posts, green canvas, sign
        box(c, 930, 40, 18, 850, "#7A4B34")
        box(c, 1772, 40, 18, 850, "#7A4B34")
        box(c, 948, 330, 824, 480, "#DCC59A")
        for i in range(9):
            box(c, 948 + i * 94, 330, 4, 480, "#CBB285")
        box(c, 948, 470, 824, 14, "#8E5836", 4)
        for i in range(9):  # bowls and jars on the shelf
            x = 975 + i * 90
            if i % 3 == 2:
                box(c, x, 404, 50, 66, "#DCEBF0", 9)
                box(c, x + 4, 430, 42, 38, ("#F0B94F", "#D9574A", "#6FB56A")[i // 3], 6)
                box(c, x - 3, 394, 56, 14, "#C4515A", 5)
            else:
                for j in range(3):
                    c.new_path()
                    c.arc(x + 30, 436 + j * 11, 32, 0, pi)
                    col(c, "#FFFDF6" if j % 2 else "#D8E4E8")
                    c.fill()
        for i in range(15):
            h = "#4FA06C" if i % 2 else "#FFFDF6"
            box(c, 900 + i * 61.4, 130, 61.6, 110, h)
            c.new_path()
            c.arc(930.7 + i * 61.4, 240, 30.7, 0, pi)
            col(c, h)
            c.fill()
        w = lebar_teks(c, str(o["nama"]), 74) + 70
        box(c, 1190 - w / 2, 20, w, 112, "#C4515A", 16)
        text(c, str(o["nama"]), 1190, 103, 74, "#FFF9EC")

    def meja(c):
        """Her counter: its top edge is y 800, free from x 950 to 1480; the soup pot stands at the right end."""
        box(c, 1500, 640, 240, 162, "#A9B2BC", 22)
        box(c, 1500, 690, 240, 14, "#8A93A5")
        box(c, 1484, 626, 272, 26, "#C9CFD6", 12)
        for x in (1478, 1738):
            box(c, x, 670, 26, 50, "#8A93A5", 10)
        el(c, 1360, 1152, 520, 24, "#000000", .15)
        box(c, 930, 800, 860, 38, "#8E5836", 10)
        box(c, 950, 838, 820, 312, "#4E93A8")
        for i in range(9):  # tiles
            for j in range(3):
                box(c, 958 + i * 90, 850 + j * 100, 82, 92, "#66A9BC" if (i + j) % 2 else "#8CC5D2", 6)
        box(c, 950, 838, 820, 12, "#000000", 0, .14)

    return [dict(gambar=ruang), dict(gambar=meja)]
