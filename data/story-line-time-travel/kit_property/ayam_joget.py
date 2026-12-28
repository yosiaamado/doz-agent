from engine.gambar import *

OPSI = dict(joget=1, lambai=0, putar_badan=0, sedih=0, tepi=True, warna="#FFD84D", gelap="#E8A92E")


def _bentuk(c, o, tepi):
    """One pass of the figure; with `tepi` everything is white and thicker: the edge of the sticker."""
    s = o["_t"] * 7.5
    j = o["joget"]
    d = 26 if tepi else 0
    w = lambda h: "#FFFFFF" if tepi else h
    pinggul, atas = 16 * j * sin(s), -10 * j * abs(sin(s))
    for q in (-1, 1):  # legs; one steps up at a time
        y = 178 - 34 * j * max(0, q * sin(s))
        line(c, [(q * 34 + pinggul, 96), (q * 44, y)], w("#E8743B"), 15 + d)
        for k in (-20, 0, 20):
            line(c, [(q * 44, y), (q * 44 + k + q * 4, y + 18)], w("#E8743B"), 12 + d)
    c.save()
    c.translate(pinggul, atas)
    c.rotate(.09 * j * sin(s))
    for a in (-.4, 0, .4):  # tail, low behind it
        line(c, [(60, 70), (112, 84 + 46 * a)], w(o["gelap"]), 22 + d)
    el(c, 0, 26, 98 + d / 2, 92 + d / 2, w(o["warna"]))
    el(c, -14, 50, 62, 54, w("#FFF3C4"))
    ayun = sin(s)
    for q in (-1, 1):  # wings: up in turn while it dances; the right one waves
        a = -.9 * ayun * q * j - .1
        if q > 0 and o["lambai"] > 0:
            a = lerp(a, -1.15 + .42 * sin(o["_t"] * 11), o["lambai"])
        elif o["lambai"] > 0:
            a = lerp(a, .7, o["lambai"])
        line(c, [(q * 82, 16), (q * (82 + 74 * cos(a)), 16 + 74 * sin(a))], w(o["gelap"]), 40 + d)
    c.translate(-pinggul * .7, 0)
    el(c, 0, -92, 74 + d / 2, 70 + d / 2, w(o["warna"]))
    for x, y, r in ((-24, -166, 17), (0, -176, 20), (24, -166, 17)):
        el(c, x, y, r + d / 2, r + d / 2, w("#D9432F"))
    if not tepi:
        sd = o["sedih"]
        for q in (-1, 1):
            el(c, q * 27, -98, 11, 14, TINTA)
            el(c, q * 27 + 4, -104, 4, 4, "#FFFFFF")
            el(c, q * 48, -74, 12, 8, "#E8604C", .4)
            line(c, [(q * 15, -124 - 8 * sd), (q * 38, -124 + 8 * sd)], TINTA, 6, sd)
        poly(c, [(-18, -84), (18, -84), (0, -58)], "#E8743B")
        el(c, 0, -52, 9, 12, "#D9432F")
    c.restore()


def gambar(c, t, o):
    """The dancing chicken of Dito's stickers. Origin: its middle; about 330 wide, 400 high."""
    c.scale(max(.08, abs(cos(o["putar_badan"] * 2 * pi))) * (1 if cos(o["putar_badan"] * 2 * pi) >= 0 else -1), 1)
    if o["tepi"]:
        _bentuk(c, o, True)
    _bentuk(c, o, False)
