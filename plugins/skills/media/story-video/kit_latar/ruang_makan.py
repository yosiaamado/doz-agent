from engine.gambar import *

OPSI = {}


def ruang(c):
    penuh(c, "#EFD3A0")
    for i in range(-8, 32):
        box(c, i * 84, -700, 3, 2600, "#DDBB80")
    x, y, w, h = 690, 70, 540, 340
    box(c, x - 22, y - 22, w + 44, h + 44, "#8E5836", 8)
    grad(c, 0, y, 0, y + h, [(0, "#FFD98A"), (1, "#FF9F5C")])
    c.rectangle(x, y, w, h)
    c.fill()
    el(c, x + w / 2, y + 230, 74, 74, "#FFF3C4")
    box(c, x + w / 2 - 7, y, 14, h, "#8E5836")
    for i, X in enumerate((190, 430)):
        box(c, X, 170, 170, 200, "#6B4A3A", 6)
        box(c, X + 14, 184, 142, 172, "#FFF3DB")
        el(c, X + 85, 250, 32, 32, "#E3A877")
        poly(c, [(X + 30, 356), (X + 50, 300), (X + 120, 300), (X + 140, 356)], "#3F7FBF" if i else "#B8405E")
    el(c, 1560, 270, 90, 90, "#6B4A3A")
    el(c, 1560, 270, 76, 76, "#FFF9EC")
    line(c, [(1560, 270), (1560, 215)], TINTA, 8)
    line(c, [(1560, 270), (1595, 290)], TINTA, 8)


def lapis(o):
    return [dict(gambar=ruang, blur=4)]
