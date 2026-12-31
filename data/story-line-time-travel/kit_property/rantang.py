from engine.gambar import *

OPSI = dict(warna="#FFF3DB", tepi="#2F8078", kertas="", bawah=False, jari="")


def _kertas(c, s, u, w):
    """The little paper with a name in marker."""
    box(c, -w / 2 + 3, -u * .62 + 4, w, u * 1.3, "#000000", 6, .2)
    box(c, -w / 2, -u * .62, w, u * 1.3, "#FFF6B8", 6)
    text(c, s, 0, u * .34, min(u, u * (w - 16) / max(1, lebar_teks(c, s, u))), "#24304F")


def _bawah(c, o):
    """Turned over: the round bottom with the paper stuck on it. Origin: its middle; radius 210."""
    el(c, 8, 12, 214, 210, "#000000", .2)
    el(c, 0, 0, 212, 208, o["tepi"])
    el(c, 0, 0, 194, 190, o["warna"])
    el(c, 0, 0, 168, 164, "#E9DCBC")
    el(c, 0, 0, 160, 156, o["warna"])
    for q in (-1, 1):
        box(c, q * 206 - 16, -40, 32, 80, "#8A93A5", 10)
    c.save()
    c.rotate(-.05)
    _kertas(c, str(o["kertas"]), 108, 290)
    c.restore()
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 236, -20 + i * 44), (q * (176 - (i % 3 == 1) * 12), -26 + i * 44)], o["jari"], 42)


def gambar(c, t, o):
    """Ibu's stacked lunch carrier: three enamel tins in a frame with a handle. Origin: its foot; about 210 x 330."""
    if o["bawah"]:
        return _bawah(c, o)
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
    if o["kertas"]:  # the paper under it, hanging out at the front
        c.save()
        c.translate(0, 26)
        c.rotate(-.04)
        _kertas(c, str(o["kertas"]), 56, 168)
        c.restore()
