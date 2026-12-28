from engine.gambar import *

OPSI = dict(asap=True)


def _piring(c, x, y, isi):
    el(c, x, y, 62, 17, "#C9D3DA")
    el(c, x, y - 4, 62, 16, "#FFFFFF")
    el(c, x, y - 5, 44, 11, "#E6ECF0")
    if isi:
        el(c, x - 8, y - 16, 28, 17, "#FFFDF6")
        el(c, x + 22, y - 12, 17, 9, "#B8652E")


def gambar(c, t, o):
    """A family dinner on a table: rice, chicken, greens, four plates. About 900 wide; origin: the table's front edge."""
    if o["asap"]:
        for i in (-1, 1):
            line(c, [(i * 20 - 10 + 9 * sin(o["_t"] * 2.2 + j * .8 + i), -128 - j * 12) for j in range(7)], "#FFFFFF", 9, .5)
    el(c, -10, -84, 78, 36, "#FFFDF6")  # the rice bowl
    c.new_path()
    c.move_to(-102, -84)
    c.curve_to(-96, -20, -60, -16, -10, -16)
    c.curve_to(40, -16, 76, -20, 82, -84)
    c.close_path()
    col(c, "#C98F5C")
    c.fill()
    for i in range(6):
        line(c, [(-84 + i * 30, -74), (-66 + i * 23, -24)], "#A9713F", 5, .7)
    el(c, 190, -24, 92, 20, "#DDE6EA")  # fried chicken
    for x, y in ((140, -44), (190, -50), (238, -42), (166, -64), (214, -66)):
        el(c, x, y, 34, 22, "#B8652E")
        el(c, x - 6, y - 6, 18, 9, "#D98A45")
    el(c, -210, -26, 86, 20, "#DDE6EA")  # greens
    for i in range(7):
        el(c, -264 + i * 18, -42 - 10 * (i % 2), 22, 15, ("#3E8E57", "#57A96C")[i % 2])
    for x in (-250, -196):
        el(c, x, -50, 9, 6, "#D9432F")
    for i, x in enumerate((-380, -110, 90, 350)):
        _piring(c, x, -8, i % 2 == 0)
    for x in (-310, 292):
        poly(c, [(x - 22, -74), (x + 22, -74), (x + 17, -8), (x - 17, -8)], "#DCEBF0")
        poly(c, [(x - 20, -56), (x + 20, -56), (x + 16, -12), (x - 16, -12)], "#D98A2B")
