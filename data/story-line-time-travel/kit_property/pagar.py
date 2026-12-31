from engine.gambar import *

OPSI = dict(buka=0, gerbang=[-330, 330], warna="#FFFDF6", gelap="#D8D2C2", kiri=-1500, kanan=1500)


def _bilah(c, x0, x1, a, b):
    n = max(1, round((x1 - x0) / 62))
    for y in (-214, -74):
        box(c, x0, y, x1 - x0, 22, b, 6)
    for i in range(n):
        x = x0 + (i + .5) * (x1 - x0) / n
        poly(c, [(x - 13, 0), (x - 13, -262), (x, -284), (x + 13, -262), (x + 13, 0)], a)
        poly(c, [(x + 5, 0), (x + 5, -274), (x + 13, -262), (x + 13, 0)], b)


def gambar(c, t, o):
    """Low white picket fence with a gate. Origin: the ground; `gerbang` gives the gate's left and right edge from there."""
    a, b = o["warna"], o["gelap"]
    g0, g1 = o["gerbang"]
    _bilah(c, o["kiri"], g0 - 22, a, b)
    _bilah(c, g1 + 22, o["kanan"], a, b)
    l = (g1 - g0) * max(.16, cos(cl(o["buka"]) * 1.45))  # the gate swings on its left hinge
    c.save()
    c.translate(g0, 0)
    _bilah(c, 0, l, a, b)
    line(c, [(8, -66), (l - 8, -200)], b, 14)
    if l > 160:
        box(c, l - 40, -170, 30, 16, "#5B6070", 6)
    c.restore()
    for x in (g0 - 14, g1 + 14):
        box(c, x - 19, -312, 38, 316, a, 8)
        box(c, x + 6, -312, 13, 316, b, 6)
        el(c, x, -322, 24, 20, a)
