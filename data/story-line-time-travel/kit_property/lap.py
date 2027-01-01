from engine.gambar import *

OPSI = dict(warna="#F0A58F", jatuh=0)


def gambar(c, t, o):
    """Kitchen cloth under a wiping hand, or a heap where it was dropped. Origin: under the hand; about 130 x 40."""
    if o["jatuh"]:
        el(c, 0, 4, 62, 15, "#000000", .14)
        poly(c, [(-60, 6), (-44, -16), (-18, -8), (4, -24), (30, -10), (52, -14), (62, 8)], o["warna"])
        line(c, [(-30, -6), (-8, 2), (20, -8)], "#FFF3DB", 5, .9)
        return
    poly(c, [(-70, 8), (-54, -14), (52, -16), (72, 6), (40, 16), (-36, 18)], o["warna"])
    line(c, [(-52, 4), (54, 0)], "#FFF3DB", 6, .9)
