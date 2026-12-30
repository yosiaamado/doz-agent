from engine.gambar import *

OPSI = dict(kain="#FFD84D", gelap="#E9B93A", kulit="#D99A68", jari="")


def gambar(c, t, o):
    """Newborn wrapped in a cloth, asleep, head to the left. Origin: the middle of the bundle; 240 x 130."""
    n = 1 + .012 * sin(o["_t"] * 2.4)
    c.scale(1, n)
    c.new_path()
    c.move_to(-104, -30)
    c.curve_to(-70, -76, 40, -62, 112, -18)
    c.curve_to(140, 6, 128, 46, 92, 52)
    c.curve_to(20, 74, -70, 72, -108, 40)
    c.close_path()
    col(c, o["kain"])
    c.fill()
    el(c, -76, -12, 64, 62, o["gelap"])
    el(c, -76, -8, 51, 50, o["kulit"])
    c.new_path()
    c.arc(-76, -46, 13, pi * .2, pi * 1.35)
    garis(c, TINTA, 6)
    for q in (-1, 1):
        c.new_path()
        c.arc(-76 + q * 20, -8, 9, .3, pi - .3)
        garis(c, TINTA, 5)
        el(c, -76 + q * 33, 9, 10, 7, "#E8604C", .35)
    c.new_path()
    c.arc(-76, 10, 8, .4, pi - .4)
    garis(c, TINTA, 4.5)
    line(c, [(-20, -46), (22, 60)], o["gelap"], 9)
    line(c, [(40, -46), (-10, 62)], o["gelap"], 9, .7)
    if o["jari"]:
        for i in range(4):
            line(c, [(66 + i * 3, 70 - i * 21), (34 + i * 5, 64 - i * 21)], o["jari"], 20)
