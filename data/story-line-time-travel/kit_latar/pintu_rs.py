from engine.gambar import *

OPSI = dict(waktu="siang", tulisan="RUMAH SAKIT", kecil="PINTU BELAKANG", pintu="buka")


def lapis(o):
    w = o["waktu"]
    gelap = {"siang": 0, "sore": .12, "malam": .42}[w]

    def luar(c):
        penuh(c, "#EAF0EC")
        for r in range(-6, 8):  # tiles
            box(c, -600, 860 - r * 124 - 2, 3200, 4, "#D8E2DC")
            for i in range(-6, 18):
                box(c, i * 190 + (r % 2) * 95, 860 - r * 124 - 124, 4, 124, "#D8E2DC")
        box(c, -600, 700, 3200, 160, "#9CCFC0")
        box(c, 560, 30, 800, 132, "#2E8F7B", 18)  # its name stays out
        text(c, str(o["tulisan"]), 960, 96, min(82, 82 * 720 / lebar_teks(c, str(o["tulisan"]), 82)), "#FFFFFF")
        text(c, str(o["kecil"]), 960, 146, 40, "#CFEDE4")
        box(c, 640, 196, 640, 30, "#B9C9C1", 8)  # canopy
        box(c, 640, 226, 640, 12, "#000000", 0, .12)
        box(c, 694, 250, 532, 616, "#7FA79B", 8)
        box(c, 716, 272, 488, 594, "#DDEBE4")
        if o["pintu"] == "buka":
            for k in range(3):  # a bright corridor
                box(c, 800 + k * 130, 300, 70, 14, "#FFFFFF", 5)
            poly(c, [(716, 866), (1204, 866), (1090, 720), (830, 720)], "#C3D6CC")
            box(c, 830, 360, 260, 360, "#CFE1D8")
            for q in (-1, 1):
                poly(c, [(960 + q * 244, 272), (960 + q * 196, 300), (960 + q * 196, 838), (960 + q * 244, 866)], "#8FBFB0")
        else:
            for q in (-1, 1):
                box(c, 960 + min(0, q) * 244 + 3, 272, 238, 594, "#8FBFB0")
                box(c, 960 + q * 122 - 62, 340, 124, 170, "#CDEBEA", 8)
                box(c, 960 + q * 26 - 7, 540, 14, 90, "#FFF9EC", 7)
        box(c, -600, 860, 3200, 1100, "#C4C4BC")
        box(c, -600, 856, 3200, 14, "#9FA39B")
        for i in range(-3, 9):
            line(c, [(960 + (i - 3) * 260, 872), (960 + (i - 3) * 620, 1900)], "#B4B4AC", 4)
        if gelap:
            box(c, -600, -700, 3200, 2600, "#141833", 0, gelap)
        if w == "malam":
            glow(c, 960, 470, 640, "#FFF3CF", .4)

    return [dict(gambar=luar)]
