import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("latar_kamar_kos", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kamar_kos.py"))
_kamar = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_kamar)

OPSI = dict(waktu="siang", buka=True)
PINTU = (1090, 250, 300, 610)


def lapis(o):
    w_ = o["waktu"]
    (dinding, lantai, lis), langit, _, (tirai, kuat) = _kamar.CAHAYA[w_]
    malam = w_ == "malam"

    def ruang(c):
        penuh(c, dinding)
        box(c, -600, 860, 3200, 1100, lantai)
        for i in range(-3, 14):
            line(c, [(i * 200 + 90, 872), (i * 200 + 90 + (i * 200 - 870) * 1.1, 1900)], "#000000", 3, .1)
        box(c, -600, 846, 3200, 20, lis)
        x, y, w, h = PINTU
        box(c, x - 24, y - 24, w + 48, h + 24, "#8E5836", 6)
        if o["buka"]:
            grad(c, 0, y, 0, y + h, [(0, langit[0]), (.55, langit[1]), (1, langit[1])])
            c.rectangle(x, y, w, h)
            c.fill()
            box(c, x, y + 190, w, h - 190, "#5A5470" if malam or w_ == "petang" else "#F0DDB4")  # the gallery outside
            for i in range(4):
                box(c, x + 18 + i * 76, y + 330, 14, 200, "#8E5836")
            box(c, x, y + 322, w, 16, "#8E5836")
            box(c, x, y + h - 80, w, 80, "#4A4560" if malam or w_ == "petang" else "#C9A878")
            poly(c, [(x + w, y), (x + w + 96, y - 30), (x + w + 96, y + h + 46), (x + w, y + h)], "#A96B42")  # the leaf, open
            poly(c, [(x + w + 20, y + 50), (x + w + 78, y + 34), (x + w + 78, y + 250), (x + w + 20, y + 248)], "#8E5836")
            el(c, x + w + 80, y + 330, 9, 12, "#F0B429")
        else:
            box(c, x, y, w, h, "#A96B42", 4)
            for j in (40, 320):
                box(c, x + 40, y + j, w - 80, 230, "#8E5836", 8)
            el(c, x + 34, y + 318, 13, 13, "#F0B429")
        poly(c, [(x - 30, 872), (x + w + 30, 872), (x + w + 80, 936), (x - 80, 936)], "#B5533F")  # doormat
        poly(c, [(x + 4, 884), (x + w - 4, 884), (x + w + 28, 924), (x - 28, 924)], "#D98A6A")
        # hooks: jacket, bag
        box(c, 700, 300, 260, 18, "#8E5836", 6)
        for q in (740, 830, 920):
            line(c, [(q, 318), (q, 338)], "#5B5148", 8)
        c.new_path()
        c.move_to(740, 332)
        c.curve_to(690, 352, 682, 420, 690, 560)
        c.line_to(790, 560)
        c.curve_to(798, 420, 790, 352, 740, 332)
        col(c, "#3E5077")
        c.fill()
        line(c, [(740, 356), (740, 556)], "#33436A", 5)
        box(c, 870, 400, 104, 130, "#D9A23C", 22)
        line(c, [(884, 408), (920, 334), (960, 408)], "#B5832A", 8)
        box(c, 888, 452, 68, 50, "#B5832A", 10)
        # switch, notice of the kos
        box(c, 1000, 500, 40, 58, "#FFF9EC", 6)
        box(c, 1011, 512, 18, 34, "#D8CDB4", 4)
        box(c, 470, 250, 170, 210, "#FFF9EC", 4)
        text(c, "TATA", 555, 306, 38, "#D9432F")
        text(c, "TERTIB", 555, 344, 38, "#D9432F")
        for i in range(4):
            box(c, 492, 366 + i * 20, 126 - (i * 41) % 50, 8, "#8A93A5", 4)
        # cupboard with a rice cooker and a gallon of water
        box(c, 330, 650, 300, 220, "#9A5E38", 8)
        box(c, 476, 666, 6, 190, "#7A4B34")
        box(c, 360, 560, 120, 92, "#FFF9EC", 30)
        box(c, 372, 604, 96, 10, "#D9432F", 4)
        el(c, 420, 556, 20, 10, "#5B6275")
        box(c, 1500, 690, 130, 180, "#ECECF0", 12)
        box(c, 1514, 560, 102, 140, "#8FC7D8", 26)
        box(c, 1538, 742, 54, 40, "#5B6275", 6)
        if malam:
            c.rectangle(-600, -700, 3200, 2600)
            col(c, "#101730", .38)
            c.fill()
            glow(c, 960, 560, 700, "#FFD98A", .3)
        elif kuat:
            c.rectangle(-600, -700, 3200, 2600)
            col(c, tirai, kuat)
            c.fill()
        if w_ == "petang":
            line(c, [(960, -700), (960, -150)], "#3A2F38", 6)
            glow(c, 960, 60, 1150, "#FFD98A", .42)
            el(c, 960, -120, 40, 46, "#FFF1C4")
            box(c, 936, -186, 48, 40, "#5B5148", 8)
        elif o["buka"] and not malam:
            poly(c, [(x, 880), (x + w, 880), (x + w - 160, 1330), (x - 420, 1330)], "#FFF1B8" if w_ != "sore" else "#FFC070", .3)

    return [dict(gambar=ruang)]
