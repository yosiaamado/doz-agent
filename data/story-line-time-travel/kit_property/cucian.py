from engine.gambar import *

OPSI = dict(keranjang=True, lipat=4)
_W = ("#F2A7B5", "#8FC7D8", "#FFF3DB", "#57A96C", "#F0B429")


def gambar(c, t, o):
    """Laundry: a basket, and beside it a folded pile. Origin: the middle under both; 420 wide, on a table."""
    if o["keranjang"]:
        for i, (x, y, r) in enumerate(((-168, -118, 46), (-104, -132, 54), (-44, -116, 44))):
            el(c, x, y, r, r * .8, _W[i])
        poly(c, [(-216, -112), (6, -112), (-14, 0), (-196, 0)], "#5B7FB8")
        box(c, -224, -122, 238, 24, "#4A6C9E", 11)
        for i in range(5):
            box(c, -184 + i * 34, -84, 14, 62, "#4A6C9E", 6)
    for i in range(int(o["lipat"])):
        box(c, 52, -30 * (i + 1), 150, 28, _W[(i + 1) % 5], 10)
        line(c, [(66, -30 * (i + 1) + 15), (180, -30 * (i + 1) + 15)], "#000000", 3, .12)
