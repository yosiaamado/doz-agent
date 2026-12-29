from engine.gambar import *

OPSI = dict(asap=True)


def gambar(c, t, o):
    """A plate of rice, a fried egg and greens. Origin: the table under it; about 260 x 110."""
    if o["asap"]:
        for i in (-1, 1):
            line(c, [(i * 26 - 10 + 8 * sin(o["_t"] * 2.2 + j * .8 + i), -96 - j * 11) for j in range(6)], "#FFFFFF", 8, .55)
    el(c, 0, -4, 118, 13, "#000000", .16)
    el(c, 0, -18, 130, 22, "#C9D3DA")
    el(c, 0, -24, 130, 21, "#FFFFFF")
    el(c, 0, -26, 100, 14, "#E6ECF0")
    c.new_path()  # rice
    c.move_to(-86, -28)
    c.curve_to(-78, -92, 24, -96, 38, -28)
    c.close_path()
    col(c, "#FFFDF6")
    c.fill()
    for x, y in ((-52, -52), (-30, -66), (-8, -50), (-40, -40), (8, -42), (-16, -74)):
        line(c, [(x, y), (x + 6, y - 2)], "#DDD3BE", 4)
    for i in range(5):
        el(c, 60 + i * 9, -36 - 7 * (i % 2), 15, 10, ("#3E8E57", "#57A96C")[i % 2])
    el(c, 2, -52, 44, 15, "#FFFFFF")
    el(c, 2, -53, 44, 14, "#FFF9EC")
    el(c, 4, -58, 17, 11, "#F0B429")
