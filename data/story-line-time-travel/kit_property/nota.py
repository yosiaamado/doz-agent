from engine.gambar import *

OPSI = dict(tanggal="2 DES 2019", jumlah="1.000 KARDUS", lingkar=0, lunas=1, lakban=0)


def gambar(c, t, o):
    """Order note of the mask factory, 560 x 640. Origin: its centre."""
    box(c, -272, -308, 560, 640, "#000000", 10, .2)
    box(c, -280, -320, 560, 640, "#FFFDF6", 10)
    box(c, -280, -320, 560, 104, "#3FA6A0", 10)
    text(c, "PABRIK MASKER", 0, -248, 58, "#FFF9EC")
    text(c, "PESANAN", 0, -160, 36, "#6E6E7A")
    text(c, str(o["jumlah"]), 0, -88, 70, "#24304F")
    for i in range(14):
        box(c, -236 + i * 34, -46, 20, 5, "#C9C2B2", 2)
    text(c, "DIPESAN", 0, 6, 38, "#6E6E7A")
    text(c, str(o["tanggal"]), 0, 108, 86, "#24304F")
    if o["lunas"] > 0:
        c.save()
        c.translate(118, 236)
        c.rotate(-.12)
        k = 1 + .6 * (1 - cl(o["lunas"]))
        c.scale(k, k)
        rr(c, -112, -42, 224, 84, 12)
        garis(c, "#3FA66B", 9, cl(o["lunas"]))
        text(c, "LUNAS", 0, 21, 58, "#3FA66B", a=cl(o["lunas"]))
        c.restore()
    lingkaran(c, 0, 82, 266, 60, o["lingkar"])
    if o["lakban"]:  # it was taped to a carton: the strip, torn off with some cardboard on it
        c.save()
        c.translate(0, -318)
        c.rotate(-.03)
        poly(c, [(-150, -34), (150, -38), (138, -14), (152, 8), (140, 34), (-146, 36), (-156, 14), (-142, -8)], "#F5E6A8", .95)
        poly(c, [(60, -36), (150, -38), (138, -14), (152, 8), (140, 34), (90, 35), (74, 6)], "#C99A60", .75)
        c.restore()


def lingkaran(c, x, y, a, b, u, warna="#D9432F"):
    """A red ring drawn by hand, 0 to 1."""
    if u <= 0:
        return
    n = max(2, int(46 * cl(u)))
    line(c, [(x + (a + 5 * sin(i * .5)) * cos(-1.9 + i * 6.6 / 45), y + (b + i * .08) * sin(-1.9 + i * 6.6 / 45)) for i in range(n)], warna, 11)
