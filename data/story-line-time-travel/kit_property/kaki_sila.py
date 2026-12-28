from engine.gambar import *

OPSI = dict(warna="#3E5077", gelap="#33436A", kulit="#D99A68", lebar=1)


def gambar(c, t, o):
    """Crossed legs of someone sitting on the floor, facing us. Origin: the hip; the floor is about 88 lower."""
    k = o["lebar"]
    el(c, 0, 78, 196 * k, 24, "#000000", .18)
    box(c, -70 * k, -10, 140 * k, 74, o["gelap"], 20)
    for q in (-1, 1):  # thighs, out to the knees
        line(c, [(q * 34 * k, 6), (q * 132 * k, 40)], o["warna"], 70)
    line(c, [(128 * k, 46), (-20 * k, 58)], o["gelap"], 54)  # the leg behind
    el(c, -44 * k, 66, 40, 21, o["kulit"])
    line(c, [(-128 * k, 46), (18 * k, 62)], o["warna"], 54)
    line(c, [(-112 * k, 70), (14 * k, 84)], o["gelap"], 5, .5)
    el(c, 46 * k, 70, 42, 22, o["kulit"])
    for i in range(3):
        el(c, (78 - i * 1) * k, 60 + i * 9, 7, 5, o["kulit"])
