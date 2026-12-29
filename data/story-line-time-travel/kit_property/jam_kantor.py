from engine.gambar import *

OPSI = dict(jam="10.00", warna="#24304F", nyala=0)


def gambar(c, t, o):
    """Round office wall clock. Origin: its centre, radius 112. `jam` sets both hands."""
    j, m = (int(x) for x in str(o["jam"]).replace(":", ".").split("."))
    if o["nyala"] > 0:
        glow(c, 0, 0, 280, "#FFD84D", .6 * o["nyala"])
    el(c, 5, 10, 112, 112, "#000000", .18)
    el(c, 0, 0, 112, 112, o["warna"])
    el(c, 0, 0, 95, 95, "#FFFDF6")
    for i in range(12):
        a = i * pi / 6
        if i % 3:
            line(c, [(84 * sin(a), -84 * cos(a)), (76 * sin(a), -76 * cos(a))], TINTA, 5)
        else:
            text(c, str(i or 12), 67 * sin(a), -67 * cos(a) + 12, 33, TINTA)
    b, a = m * pi / 30, (j % 12 + m / 60) * pi / 6
    line(c, [(0, 0), (46 * sin(a), -46 * cos(a))], TINTA, 12)
    line(c, [(-12 * sin(b), 12 * cos(b)), (76 * sin(b), -76 * cos(b))], TINTA, 8)
    s = int(o["_t"]) * pi / 30
    line(c, [(0, 0), (78 * sin(s), -78 * cos(s))], "#D9432F", 3)
    el(c, 0, 0, 9, 9, "#D9432F")
