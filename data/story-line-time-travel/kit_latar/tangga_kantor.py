from engine.gambar import *

OPSI = dict(lantai=5)


def lapis(o):
    def ruang(c):
        penuh(c, "#CFDCE3")
        box(c, -600, -700, 3200, 380, "#E6EEF2")
        box(c, 540, -200, 270, 470, "#FFFFFF", 8)  # window on the half landing
        box(c, 556, -184, 238, 438, "#8FD3EC")
        for i, h in enumerate((150, 230, 110)):
            box(c, 566 + i * 76, 254 - h, 62, h, ("#A9C9D6", "#BFD8E0")[i % 2])
        box(c, 668, -184, 12, 438, "#FFFFFF")
        if o["lantai"] != "":
            text(c, "LANTAI", 1005, 120, 84, "#2F6F8F")
            text(c, str(o["lantai"]), 1005, 300, 200, "#2F6F8F")
        # steps: front edge y and half width, from the landing up
        y, w, h = 1290, 500, 95.
        baris = []
        for i in range(8):
            baris.append((y, w, h))
            y -= h * 1.42
            w -= 12
            h *= .895 if i > 2 else 1
        puncak = y
        box(c, 960 - w - 10, puncak - 4, 2 * w + 20, 40, "#B4C0C9")
        for y, w, h in reversed(baris):
            box(c, 960 - w, y - h * 1.42, 2 * w, h * .44, "#EDE6DA")   # tread
            box(c, 960 - w, y - h, 2 * w, h + 2, "#C2B8A8")            # riser
            box(c, 960 - w, y - h - 3, 2 * w, 12, "#E0A63A")           # yellow edge
        for q in (-1, 1):  # side walls with a rail
            w0, w1, y1 = 500, baris[-1][1], puncak
            poly(c, [(960 + q * w0, 1290), (960 + q * w1, y1), (960 + q * w1, 230), (960 + q * 470, 230), (960 + q * 1700, -100), (960 + q * 1700, 1290)], "#B7C8D2")
            line(c, [(960 + q * (w0 + 24), 860), (960 + q * (w1 + 14), y1 - 160)], "#8E5836", 26)
            for k in (.15, .6):
                xx, yy = lerp(w0 + 24, w1 + 14, k), lerp(860, y1 - 160, k)
                line(c, [(960 + q * xx, yy), (960 + q * (xx + 4), yy + 70)], "#7F8798", 12)
        box(c, -600, 1290, 3200, 700, "#A9B4BC")
        box(c, -600, 1290, 3200, 10, "#8D99A2")
        poly(c, [(560, 240), (800, 240), (1240, 1290), (760, 1290)], "#FFF6CF", .16)  # daylight
    return [dict(gambar=ruang)]
