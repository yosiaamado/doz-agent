from engine.gambar import *

OPSI = {}


def ruang(c):
    penuh(c, "#F2E2BD")
    for i in range(-8, 34):
        for j in range(5):
            box(c, i * 80 + 2, 470 + j * 80, 76, 76, "#7DB7A6" if (i + j) % 2 else "#93C7B7", 5)
    x, y, w, h = 250, 90, 430, 330
    box(c, x - 22, y - 22, w + 44, h + 44, "#8E5836", 8)
    grad(c, 0, y, 0, y + h, [(0, "#FFF0BE"), (1, "#FFD58A")])
    c.rectangle(x, y, w, h)
    c.fill()
    box(c, x + w / 2 - 7, y, 14, h, "#8E5836")
    box(c, x, y + h / 2 - 6, w, 12, "#8E5836")
    box(c, 1330, 190, 470, 20, "#8E5836", 4)
    for i, (warna, t) in enumerate((("#D9432F", 90), ("#F0B429", 70), ("#3F7FBF", 100), ("#FFF9EC", 64))):
        box(c, 1360 + i * 108, 190 - t, 78, t, warna, 12)
        box(c, 1366 + i * 108, 180 - t, 66, 16, "#4A3A38", 6)
    for i in range(3):
        X = 1390 + i * 120
        line(c, [(X, 214), (X, 290)], "#6B4A3A", 8)
        el(c, X, 330, 42, 42, "#5A5A66")
        el(c, X, 330, 32, 32, "#74747F")
    box(c, -600, 790, 3200, 40, "#C98A5B")
    box(c, -600, 826, 3200, 1200, "#A9683F")
    for i in range(-2, 8):
        box(c, i * 330 + 20, 860, 290, 300, "#B97A4C", 10)
        el(c, i * 330 + 280, 900, 10, 10, "#F0B429")
        box(c, i * 330 + 20, 1185, 290, 320, "#B97A4C", 10)
    box(c, 1150, 735, 430, 58, "#4A4A55", 12)
    for i in range(4):
        el(c, 1230 + i * 90, 765, 14, 14, "#D9D9E0")


def lapis(o):
    return [dict(gambar=ruang, blur=3)]
