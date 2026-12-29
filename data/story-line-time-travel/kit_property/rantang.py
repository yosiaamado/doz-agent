from engine.gambar import *

OPSI = dict(warna="#FFF3DB", tepi="#2F8078")


def gambar(c, t, o):
    """Ibu's stacked lunch carrier: three enamel tins in a frame with a handle. Origin: its foot; about 210 x 330."""
    a, e = o["warna"], o["tepi"]
    el(c, 4, -2, 112, 14, "#000000", .16)
    c.new_path()
    c.move_to(-94, -40)
    c.line_to(-94, -250)
    c.curve_to(-94, -330, 94, -330, 94, -250)
    c.line_to(94, -40)
    garis(c, "#8A93A5", 13)
    box(c, -36, -322, 72, 26, "#8E5836", 12)
    for i in range(3):
        y = -78 - i * 72
        box(c, -84, y, 168, 74, a, 14)
        box(c, 40, y, 44, 74, "#D9C49C", 14, .6)
        box(c, -90, y - 6, 180, 16, e, 8)
        for x in (-44, 0, 44):
            for k in range(5):
                el(c, x + 8 * cos(k * 1.257), y + 42 + 8 * sin(k * 1.257), 5.5, 5.5, "#D9636B")
            el(c, x, y + 42, 4.5, 4.5, "#F0B429")
    c.new_path()  # lid
    c.move_to(-86, -228)
    c.curve_to(-60, -262, 60, -262, 86, -228)
    c.close_path()
    col(c, e)
    c.fill()
    el(c, 0, -258, 14, 10, "#F0B429")
