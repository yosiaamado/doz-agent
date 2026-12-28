from engine.gambar import *

OPSI = dict(warna="#4F6E8C", gelap="#3D566F")


def gambar(c, t, o):
    """Small plastic bin seen from the front. Origin: the middle of its foot; 150 wide at the rim, 170 high."""
    el(c, 0, 2, 78, 12, "#000000", .16)
    poly(c, [(-76, -168), (76, -168), (58, 0), (-58, 0)], o["warna"])
    for x in (-40, -13, 13, 40):
        line(c, [(x * 1.12, -132), (x * .92, -22)], o["gelap"], 9)
    box(c, -84, -180, 168, 28, o["gelap"], 12)
