from engine.gambar import *

OPSI = dict(warna="#7A4B34", terang="#8F5D43", motif="#E0B070", ayun=1)


def gambar(c, t, o):
    """Lap and legs of someone in a long skirt who sits sideways, towards us. Origin: the hip, on the seat."""
    g = 3 * sin(o["_t"] * 5) * o["ayun"]
    for q in (-1, 1):  # feet hang, toes to one side
        line(c, [(-26 + q * 21 + g, 150), (-28 + q * 21 + g, 176)], "#E3A877", 26)
        line(c, [(-28 + q * 21 + g, 188), (-54 + q * 21 + g, 192)], "#3B2A2A", 20)
    c.save()  # from the knees down
    c.move_to(-84, -6)
    c.line_to(72, -6)
    c.curve_to(62, 60, 44, 110, 34 + g, 158)
    c.line_to(-72 + g, 158)
    c.curve_to(-80, 110, -88, 60, -84, -6)
    c.close_path()
    col(c, o["warna"])
    c.fill_preserve()
    c.clip()
    _batik(c, o["motif"], 24, 170, .8)
    box(c, 34, -10, 60, 190, "#000000", 0, .12)
    c.restore()
    c.save()  # the thighs come towards us: a lap, lighter, with the knees as its edge
    rr(c, -92, -50, 172, 82, 38)
    col(c, o["terang"])
    c.fill_preserve()
    c.clip()
    _batik(c, o["motif"], -36, 30, 1)
    c.restore()
    c.new_path()
    c.move_to(-82, 14)
    c.curve_to(-50, 40, -22, 38, -6, 24)
    c.curve_to(10, 38, 44, 40, 70, 14)
    garis(c, "#5C3626", 7, .8)
    line(c, [(-6, 24), (-10, -14)], "#5C3626", 5, .5)


def _batik(c, warna, y0, y1, a):
    y, i = y0, 0
    while y < y1:
        for x in range(-110 + (i % 2) * 17, 110, 34):
            poly(c, [(x, y - 10), (x + 10, y), (x, y + 10), (x - 10, y)], warna, a)
        y, i = y + 26, i + 1
