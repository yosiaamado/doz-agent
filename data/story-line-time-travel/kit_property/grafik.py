from engine.gambar import *

OPSI = dict(nilai=[1, 2, 4, 9, 20, 45], label=["2015", "2016", "2017", "2018", "2019", "2020"], jadi=1, judul="", warna="#3FA66B")


def gambar(c, t, o):
    box(c, -330, -222, 660, 460, "#000000", 24, .14)
    box(c, -330, -230, 660, 460, "#FFF9EC", 24)
    if o["judul"]:
        text(c, str(o["judul"]), 0, -172, 38, TINTA)
    n, puncak = len(o["nilai"]), max(o["nilai"]) or 1
    lebar = 580 / n
    line(c, [(-295, 165), (295, 165)], "#8A7A70", 5)
    for i, v in enumerate(o["nilai"]):
        u = ease(o["jadi"] * n, i, i + 1)
        x, h = -290 + i * lebar, 290 * v / puncak * u
        if h > 1:
            box(c, x + lebar * .15, 163 - h, lebar * .7, h, o["warna"], min(10, h / 2))
        if i < len(o["label"]):
            text(c, str(o["label"][i]), x + lebar / 2, 204, 27, "#6B4A3A")
