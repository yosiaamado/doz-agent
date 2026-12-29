from engine.gambar import *

OPSI = dict(penuh=1, jumlah=2, warna="#FFF3DB", tepi="#2F8078", jari="")


def _susun(c, o, isi, penuh):
    a, e = o["warna"], o["tepi"]
    box(c, -84, -74, 168, 74, a, 18)
    box(c, 40, -74, 44, 74, "#D9C49C", 14, .6)
    for x in (-44, 0, 44):
        for k in range(5):
            el(c, x + 8 * cos(k * 1.257), -28 + 8 * sin(k * 1.257), 5.5, 5.5, "#D9636B")
        el(c, x, -28, 4.5, 4.5, "#F0B429")
    el(c, 0, -76, 92, 30, e)
    el(c, 0, -76, 80, 23, "#C9B48C")
    el(c, 0, -70, 70, 16, "#E9DAB6")
    if penuh > 0:
        if isi == 0:  # rice with an egg
            el(c, 0, -80, 74 * (.55 + .45 * penuh), 27 * penuh, "#FFFFFF")
            if penuh > .4:
                el(c, 14, -94, 34, 13, "#FFF9EC")
                el(c, 14, -97, 15, 8, "#F0B429")
        else:  # chicken and greens
            for i, (x, w) in enumerate(((-40, "#A65A2E"), (-4, "#C07A3E"), (34, "#A65A2E"))):
                if i < 3 * penuh:
                    el(c, x, -84 - (i % 2) * 6, 28, 17, w)
            for i in range(int(5 * penuh)):
                el(c, -52 + i * 26, -72, 15, 7, ("#3E8E57", "#57A96C")[i % 2])


def gambar(c, t, o):
    """Tins of Ibu's rantang, opened and side by side. Origin: the middle of their feet; one tin is 184 x 106."""
    n = int(o["jumlah"])
    for i in range(n):
        c.save()
        c.translate((i - (n - 1) / 2) * 150, (i % 2) * 14)
        el(c, 0, 0, 96, 13, "#000000", .16)
        _susun(c, o, i, o["penuh"])
        c.restore()
    if o["jari"]:
        for i in range(4):
            line(c, [(92, -60 + i * 17), (56, -62 + i * 17)], o["jari"], 19)
