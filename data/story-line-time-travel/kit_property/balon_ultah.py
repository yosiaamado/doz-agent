from engine.gambar import *

OPSI = dict(kempis=.5)


def gambar(c, t, o):
    for i, (x, y, w, k) in enumerate(((-46, -300, "#E58A7B", 0), (40, -340, "#F0B429", 0), (92, -190, "#6FA8D8", 1))):
        s = 1 - .34 * o["kempis"] * k
        x += 5 * sin(o["_t"] * 1.1 + i)
        y += 120 * o["kempis"] * k
        c.new_path()
        c.move_to(x, y + 62 * s)
        c.curve_to(x + 14, y + 130, -6, -60, 0, 0)
        garis(c, "#FFF9EC", 4, .8)
        el(c, x, y, 52 * s, 62 * s, w)
        poly(c, [(x - 9, y + 72 * s), (x + 9, y + 72 * s), (x, y + 56 * s)], w)
        el(c, x - 18 * s, y - 24 * s, 10 * s, 15 * s, "#FFFFFF", .45)
