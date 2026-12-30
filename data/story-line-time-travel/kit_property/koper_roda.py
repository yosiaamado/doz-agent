from engine.gambar import *

OPSI = dict(warna="#E8743B", gelap="#C95A26", debu=0)


def gambar(c, t, o):
    """Travel suitcase on wheels, handle pulled out. Origin: the floor under it; 200 wide, 420 high with the handle."""
    el(c, 0, 0, 116, 12, "#000000", .16)
    for q in (-1, 1):
        box(c, q * 52 - 7, -424, 14, 150, "#7F8798", 4)
        el(c, q * 66, -12, 14, 14, "#2B2F3B")
    box(c, -64, -432, 128, 24, "#3A3F4E", 11)
    box(c, -100, -296, 200, 280, o["warna"], 26)
    for i in (-1, 0, 1):
        box(c, i * 50 - 7, -272, 14, 232, o["gelap"], 7)
    box(c, -100, -170, 200, 16, o["gelap"])
    box(c, 40, -248, 46, 34, "#FFD84D", 6)
    if o["debu"] > 0:  # nobody has touched it for months
        d = o["debu"]
        c.save()
        rr(c, -100, -296, 200, 280, 26)
        c.clip()
        box(c, -100, -296, 200, 280, "#B9A98A", 0, .34 * d)
        for i in range(9):
            el(c, -92 + i * 23, -294, 20, 15 + 5 * (i % 3), "#D8CDB8", d)
        c.restore()
        for q in ((-1, -92, -40), (1, 92, -52)):
            line(c, [(q[1], -296), (q[1] * .55, -340), (q[1] * .5, -380)], "#FFFFFF", 2.5, .6 * d)
