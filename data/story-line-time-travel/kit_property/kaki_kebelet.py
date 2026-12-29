from engine.gambar import *

OPSI = dict(warna="#3A3F52", gelap="#2C3040", sepatu="#3B2A2A", goyang=1)


def gambar(c, t, o):
    """Legs crossed tight: someone who has to go. Origin: the hip; the floor is 206 lower."""
    g = 7 * o["goyang"] * sin(o["_t"] * 9)
    el(c, 0, 204, 104, 12, "#000000", .16)
    box(c, -84, -22, 168, 54, o["warna"], 22)
    for q, h in ((1, o["gelap"]), (-1, o["warna"])):  # the second leg passes in front
        line(c, [(q * 42, 4), (-q * 6 + g, 96), (-q * 48, 186)], h, 56)
        el(c, -q * 56, 194, 42, 20, o["sepatu"])
    line(c, [(-34, 34), (4 + g, 98)], "#000000", 5, .16)
