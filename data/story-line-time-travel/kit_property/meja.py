from engine.gambar import *

OPSI = dict(lebar=900, warna="#A9714A", tinggi=330, papan=.55)


def gambar(c, t, o):
    w, h = o["lebar"], o["tinggi"]
    c.save()
    c.rectangle(-w / 2 - 20, 0, w + 40, h)
    c.clip()
    box(c, -w / 2 + 24, 20, w - 48, h * o["papan"], o["warna"], 6)
    box(c, -w / 2 + 24, 20, w - 48, h * o["papan"], "#000000", 6, .22)
    for q in (-1, 1):
        box(c, q * (w / 2 - 46) - 22, 20, 44, h - 20, o["warna"], 6)
        box(c, q * (w / 2 - 46) - 22, 20, 44, h - 20, "#000000", 6, .12)
    c.restore()
    box(c, -w / 2, 0, w, 36, o["warna"], 12)
