from engine.gambar import *

OPSI = dict(jumlah=1, warna="#8E5836")


def _satu(c, t, warna):
    a = .32 * cos(t * pi * 2)  # one swing a second: tick on one side, tock on the other
    c.save()
    c.translate(0, 74)
    c.rotate(a)
    line(c, [(0, 0), (0, 104)], "#C98F2B", 8)
    el(c, 0, 112, 25, 25, "#F0B429")
    c.restore()
    el(c, 3, 8, 104, 104, "#000000", .15)
    el(c, 0, 0, 104, 104, warna)
    el(c, 0, 0, 86, 86, "#FFF9EC")
    for i in range(12):
        b = i * pi / 6
        line(c, [(74 * sin(b), -74 * cos(b)), ((60 if i % 3 == 0 else 67) * sin(b), -(60 if i % 3 == 0 else 67) * cos(b))], TINTA, 7 if i % 3 == 0 else 4)
    line(c, [(0, 0), (-30, 30)], TINTA, 10)
    line(c, [(0, 0), (0, -56)], TINTA, 7)
    s = floor_detik(t)
    line(c, [(0, 0), (64 * sin(s), -64 * cos(s))], "#D9432F", 4)
    el(c, 0, 0, 9, 9, "#D9432F")


def floor_detik(t):
    return int(t * 2) * pi / 30


def gambar(c, t, o):
    """A wall clock with a pendulum. With `jumlah` above 1, rows of them. Origin: the (first) clock's centre."""
    n = max(1, math.ceil(o["jumlah"] - 1e-6))
    if n == 1:
        return _satu(c, t, o["warna"])
    lajur = 4
    for i in range(n):
        u = cl(o["jumlah"] - i)
        b, k = divmod(i, lajur)
        c.save()
        c.translate((k - (lajur - 1) / 2) * 232, (b - (math.ceil(n / lajur) - 1) / 2) * 268)
        c.scale(u, u)
        _satu(c, t, ("#8E5836", "#D9432F", "#3FA6A0", "#4E8FB8", "#C98F2B")[(i * 3 + b) % 5])
        c.restore()
