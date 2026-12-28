from engine.gambar import *

OPSI = dict(lubang=0, gantungan=False, ayun=0)
DASAR, GELAP = "#7B57A8", "#5F4189"
BUNGA = ("#FFD84D", "#FF9EC0")


def kain(c, x0, y0, x1, y1, k=1.):
    """The cloth: large yellow and pink flowers on purple. Fills the current clip from (x0, y0) to (x1, y1)."""
    box(c, x0, y0, x1 - x0, y1 - y0, DASAR)
    n = 0
    y = y0 + 22 * k
    while y < y1 + 30 * k:
        x = x0 + (20 if n % 2 else 52) * k
        m = n
        while x < x1 + 30 * k:
            h = BUNGA[m % 2]
            for i in range(5):
                a = i * 2 * pi / 5 + m
                el(c, x + 10 * k * cos(a), y + 10 * k * sin(a), 8 * k, 8 * k, h)
            el(c, x, y, 6 * k, 6 * k, "#FFF9EC")
            el(c, x + 32 * k, y + 4 * k, 4 * k, 4 * k, "#B79BE0")
            x += 64 * k
            m += 1
        y += 44 * k
        n += 1


def _bentuk(c):
    c.new_path()
    c.move_to(-52, 0)
    c.curve_to(-30, 34, 30, 34, 52, 0)
    c.line_to(118, 22)
    c.line_to(176, 132)
    c.line_to(116, 158)
    c.line_to(104, 128)
    c.curve_to(112, 260, 142, 380, 176, 486)
    c.curve_to(90, 512, -90, 512, -176, 486)
    c.curve_to(-142, 380, -112, 260, -104, 128)
    c.line_to(-116, 158)
    c.line_to(-176, 132)
    c.line_to(-118, 22)
    c.close_path()


TITIK = ((-54, 170), (52, 196), (-62, 330), (44, 356), (112, 318), (-8, 60))


def gambar(c, t, o):
    """A house dress seen from the front; the collar's middle is the origin. `lubang` cuts phones out of it."""
    c.rotate(o["ayun"] * .05 * sin(o["_t"] * 1.6))
    if o["gantungan"]:
        line(c, [(-112, 26), (0, -34), (112, 26)], "#8E5836", 12)
        c.new_path()
        c.arc(0, -56, 18, -pi, pi * .5)
        garis(c, "#7B8296", 7)
    c.push_group()
    _bentuk(c)
    c.save()
    c.clip()
    kain(c, -190, -10, 190, 520)
    box(c, 74, 130, 140, 400, GELAP, 0, .3)
    for x in (-60, 0, 62):
        line(c, [(x * .7, 250), (x * 1.5, 520)], GELAP, 6, .5)
    c.restore()
    c.new_path()
    c.move_to(-52, 2)
    c.curve_to(-30, 36, 30, 36, 52, 2)
    garis(c, "#FFD84D", 9)
    for q in (-1, 1):
        line(c, [(q * 172, 134), (q * 118, 156)], "#FFD84D", 8)
    n = int(o["lubang"])
    c.set_operator(cr.OPERATOR_DEST_OUT)
    for x, y in TITIK[:n]:
        rr(c, x - 31, y - 52, 62, 104, 13)
        c.fill()
    c.set_operator(cr.OPERATOR_OVER)
    for x, y in TITIK[:n]:  # the cut edge
        rr(c, x - 31, y - 52, 62, 104, 13)
        garis(c, "#E8DDF7", 5)
    c.pop_group_to_source()
    c.paint()
