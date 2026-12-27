from engine.gambar import *

OPSI = dict(benang=None)


def gambar(c, t, o):
    if o["benang"]:
        hx_, hy = o["_ke_lokal"](*o["benang"])
        c.new_path()
        c.move_to(hx_, hy)
        c.curve_to(hx_ * .78, hy * .96 + 20, hx_ * .45, hy * .62, 0, 0)
        garis(c, "#FFF9EC", 2, .7)
    c.save()
    c.rotate(.25 * sin(o["_t"] * 1.6))
    poly(c, [(0, -60), (44, 0), (0, 72), (-44, 0)], "#E8433B")
    poly(c, [(0, -60), (44, 0), (0, 0)], "#F0B429")
    poly(c, [(0, 72), (-44, 0), (0, 0)], "#F0B429")
    line(c, [(14 * sin(i * .7 + o["_t"] * 5) * i / 9, 72 + i * 13) for i in range(10)], "#FFF9EC", 5)
    c.restore()
