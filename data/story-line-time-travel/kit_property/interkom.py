from engine.gambar import *

OPSI = dict(nyala=0)


def gambar(c, t, o):
    """Emergency speaker on the wall of a lift. Origin: its middle; 130 x 170."""
    box(c, -65, -85, 130, 170, "#A9803F", 14)
    box(c, -57, -77, 114, 154, "#D9B36A", 10)
    for i in range(4):
        for j in range(4):
            el(c, -30 + i * 20, -52 + j * 18, 5, 5, "#5B4350")
    el(c, 0, 46, 24, 24, "#8E2B24")
    el(c, 0, 44, 20, 20, "#FF6B57" if o["nyala"] else "#D9432F")
    if o["nyala"]:
        for i in range(3):
            u = (o["_t"] * 1.6 + i / 3) % 1
            c.new_path()
            c.arc(-66, -24, 30 + 70 * u, pi * .8, pi * 1.2)
            garis(c, "#FFF6CF", 9, .8 * (1 - u))
