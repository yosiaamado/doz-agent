from engine.gambar import *

OPSI = dict(lepas=0, warna="#A06C34", gelap="#74481C")


def gambar(c, t, o):
    """A strip of brown tape across a mouth. Origin: the mouth. It peels off from the left and falls."""
    u = o["lepas"]
    jatuh = max(0, u - .5) * 2
    c.translate(52 + 16 * u, 230 * jatuh ** 2)
    c.rotate(-1.35 * min(1, u * 2) - .6 * jatuh)
    c.translate(-52, 0)
    p = [(-66, -20), (-58, -10), (-67, 0), (-58, 10), (-66, 20), (66, 20), (58, 10), (67, 0), (58, -10), (66, -20)]
    poly(c, [(x + 2, y + 5) for x, y in p], "#000000", .16)
    poly(c, p, o["warna"])
    for x in (-30, 6, 38):
        line(c, [(x, -13), (x - 6, 13)], o["gelap"], 3, .55)
    line(c, [(-52, -12), (52, -12)], "#FFFFFF", 4, .25)
