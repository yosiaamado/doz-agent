from engine.gambar import *

OPSI = dict(bentuk="gula", keluar=0)


def _gula(c, x=0, y=0):
    c.new_path()
    c.move_to(x - 74, y)
    c.curve_to(x - 70, y - 96, x + 70, y - 96, x + 74, y)
    c.close_path()
    col(c, "#8A4520")
    c.fill()
    c.new_path()
    c.move_to(x + 20, y)
    c.curve_to(x + 60, y - 30, x + 40, y - 66, x + 22, y - 70)
    c.curve_to(x + 60, y - 62, x + 72, y - 34, x + 74, y)
    c.close_path()
    col(c, "#6B3316")
    c.fill()
    el(c, x - 26, y - 50, 18, 9, "#C27A45", .8)
    line(c, [(x - 60, y - 22), (x + 62, y - 24)], "#57A96C", 13)  # palm leaf tie
    line(c, [(x - 4, y - 24), (x - 24, y - 44)], "#57A96C", 9)
    line(c, [(x - 4, y - 24), (x + 20, y - 46)], "#57A96C", 9)


def gambar(c, t, o):
    """Half a dome of palm sugar tied with a leaf, 148 x 72, origin the middle of its base; or the cloth bag it comes in."""
    if o["bentuk"] == "gula":
        return _gula(c)
    for q in (-1, 1):  # bag, origin: where the hand holds its straps
        line(c, [(0, 4), (q * 44, 92)], "#D69E38", 11)
    _gula(c, 0, lerp(190, 112, o["keluar"]))
    poly(c, [(-78, 88), (78, 88), (90, 262), (-90, 262)], "#F0B94F")
    poly(c, [(40, 88), (78, 88), (90, 262), (50, 262)], "#D69E38")
    box(c, -80, 84, 160, 16, "#D69E38", 6)
    el(c, -14, 178, 30, 30, "#FFF3DB")
    line(c, [(-26, 178), (-2, 178)], "#D69E38", 6)
