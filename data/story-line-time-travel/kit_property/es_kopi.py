from engine.gambar import *

OPSI = dict(penuh=1, gula=1, merek=True, sedotan=True, warna="#CFA273", jari="", bayang="")


def _dinding(y):
    """Half the width of the cup at height y (0 the base, -200 the rim)."""
    return lerp(46, 64, cl(-y / 200))


def gambar(c, t, o):
    """Iced milk coffee in a clear cup, palm sugar running down the inside. Origin: the middle of its base; 128 x 200, the straw's tip at [26, -290]."""
    el(c, 0, 1, 58, 9, "#000000", .16)
    if o["sedotan"]:
        line(c, [(-4, -30), (18, -222), (26, -290)], "#E8743B", 13)
    bentuk = [(-64, -200), (64, -200), (46, 0), (-46, 0)]
    poly(c, bentuk, "#EAF5F7", .92)
    c.save()
    c.new_path()
    for q in bentuk:
        c.line_to(*q)
    c.close_path()
    c.clip()
    atas = -176 * cl(o["penuh"])
    if o["penuh"] > 0:
        box(c, -70, atas, 140, -atas, o["warna"])
        box(c, -70, atas, 140, 10, "#F3E2C6")
        for i, (x, y, r) in enumerate(((-30, 26, .2), (14, 34, -.3), (36, 74, .4), (-14, 78, .1))):  # ice
            if -atas > y + 20:
                c.save()
                c.translate(x, atas + y + 2 * sin(o["_t"] * 1.6 + i))
                c.rotate(r)
                box(c, -17, -17, 34, 34, "#FFFFFF", 7, .5)
                c.restore()
    g = cl(o["gula"])
    if g > 0:
        for i, (x, w, h) in enumerate(((-55, 17, .9), (-31, 9, .5), (-6, 12, .72), (22, 9, .42), (53, 18, .94))):  # sugar streaks
            u = cl(g * 1.5 - i % 3 * .22)
            if u > 0:
                line(c, [(x, -170), (x * .92 + 3 * sin(i * 2 + 1), -170 + 80 * h * u), (x * .84, -170 + 160 * h * u)], "#6B3316", w)
                el(c, x * .84, -170 + 160 * h * u, w * .66, w * .8, "#6B3316")
        box(c, -70, -22 * g, 140, 24, "#5A2A12")
    box(c, 36, -200, 40, 200, "#000000", 0, .07)
    c.restore()
    line(c, [(-48, -180), (-38, -40)], "#FFFFFF", 7, .6)
    box(c, -70, -212, 140, 20, "#FFFFFF", 9)
    box(c, -70, -200, 140, 8, "#C9D6DA", 4, .8)
    if o["merek"]:
        box(c, -47, -134, 94, 66, "#FFF9EC", 12)
        box(c, -43, -130, 86, 58, "#8A4B2E", 9)
        text(c, "KOPI", 0, -104, 25, "#FFD84D")
        text(c, "KENALAN", 0, -82, 17.5, "#FFF9EC")
    if o["jari"]:  # a hand round the cup, from the right
        el(c, 68, -66, 30, 44, o["jari"])
        for i in range(4):
            y = -98 + i * 22
            line(c, [(66, y), (24 + (i % 3 == 0) * 8, y + 2)], o["bayang"] or "#BC7D4E", 25)
            line(c, [(66, y), (24 + (i % 3 == 0) * 8, y)], o["jari"], 21)
