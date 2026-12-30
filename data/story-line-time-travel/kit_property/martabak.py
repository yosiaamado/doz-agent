from engine.gambar import *

OPSI = dict(potong=1, ambil=0, teks="GOTONG", label="IKUT PUNYA")
_KULIT = (("#A9714A", "#C4515A"), ("#E3A877", "#3FA6A0"), ("#8E5A38", "#F0B429"), ("#D99A68", "#5B7FB8"), ("#C98A5B", "#7D5A9B"), ("#E3A877", "#2E8453"))


def _iris(c, n):
    a, b = -pi / 2 + n * pi / 3 - pi / 6, -pi / 2 + n * pi / 3 + pi / 6
    for r, w in ((330, "#A8651F"), (312, "#E2A03C"), (286, "#F6D27A")):
        c.new_path()
        c.move_to(0, 0)
        c.arc(0, 0, r, a, b)
        c.close_path()
        col(c, w)
        c.fill()
    r = random.Random(n + 2)
    for _ in range(16):  # chocolate and peanuts
        q, s = a + .1 + r.random() * (b - a - .2), 90 + r.random() * 170
        el(c, s * cos(q), s * sin(q), 9, 6, r.choice(("#5E3420", "#5E3420", "#C98A3B")))


def gambar(c, t, o):
    """A round martabak from above, six slices, and six hands that each take one. Origin: its centre, radius 330."""
    el(c, 0, 20, 392, 392, "#000000", .2)
    el(c, 0, 0, 392, 392, "#E9E2D3")
    el(c, 0, 0, 362, 362, "#FFFDF6")
    for n in range(6):
        m = -pi / 2 + n * pi / 3
        u = ease(o["ambil"] * 1.6 - n * .1, 0, 1)
        d = 12 * o["potong"] + 250 * u
        X, Y = d * cos(m), d * sin(m)
        kul, baju = _KULIT[n]
        if o["ambil"] > 0:  # the arm comes from outside, thumb over the crust
            v = ease(o["ambil"] * 3 - n * .12, 0, 1)
            hx_, hy = X + (300 + 420 * (1 - v)) * cos(m), Y + (300 + 420 * (1 - v)) * sin(m)
            line(c, [(hx_ + 700 * cos(m), hy + 700 * sin(m)), (hx_ + 170 * cos(m), hy + 170 * sin(m))], baju, 110)
            line(c, [(hx_ + 170 * cos(m), hy + 170 * sin(m)), (hx_ + 30 * cos(m), hy + 30 * sin(m))], kul, 74)
        c.save()
        c.translate(X, Y)
        _iris(c, n)
        c.restore()
        if o["ambil"] > 0:
            el(c, hx_ + 10 * cos(m), hy + 10 * sin(m), 58, 58, kul)
            p, q = -sin(m), cos(m)
            for s in (-1, 1):
                line(c, [(hx_ + s * 34 * p, hy + s * 34 * q), (hx_ - 58 * cos(m) + s * 26 * p, hy - 58 * sin(m) + s * 26 * q)], kul, 30)
    if o["teks"]:
        text(c, str(o["teks"]), 0, 38, 118, "#C4405A", tepi="#FFF9EC", tebal_tepi=30, a=1 - ease(o["ambil"], .1, .4))
