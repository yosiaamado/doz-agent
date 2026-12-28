from engine.gambar import *

OPSI = dict(sisi="kiri", warna="#F2B45C", redup=0)


def gambar(c, t, o):
    """One half of the screen, with whatever belongs to that choice; children in pixels of 1080x1920."""
    kiri = o["sisi"] == "kiri"
    p = [(-40, -40), (576, -40), (504, 1960), (-40, 1960)] if kiri else [(576, -40), (1120, -40), (1120, 1960), (504, 1960)]
    c.save()
    c.new_path()
    for x, y in p:
        c.line_to(x, y)
    c.close_path()
    c.clip()
    col(c, o["warna"])
    c.paint()
    for i in range(9):  # rays from the lower middle, so that a flat half is not empty
        a = -pi / 2 + (i - 4) * .3
        X = 270 if kiri else 810
        poly(c, [(X, 1300), (X + 2200 * cos(a - .06), 1300 + 2200 * sin(a - .06)), (X + 2200 * cos(a + .06), 1300 + 2200 * sin(a + .06))], "#FFFFFF", .13)
    o["_isi"](c)
    if o["redup"] > 0:
        col(c, "#15131F", .78 * o["redup"])
        c.paint()
    c.restore()
    line(c, [(576, -40), (504, 1960)], "#FFFDF6", 14)
