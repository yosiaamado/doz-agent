from engine.gambar import *

OPSI = dict(kolom=4, baris=6, ukuran=190, jarak=226, silang=0, centang=0, jatuh=0, tuju=-1)


def kotak(c, u, silang=0., centang=0., pilih=False):
    """One video that is never shown: a grey box with a play sign, crossed out or approved."""
    if pilih:
        box(c, -u / 2 - 9, -u / 2 - 9, u + 18, u + 18, "#FFD84D", u * .16)
    box(c, -u / 2, -u / 2, u, u, "#8C90A3", u * .12)
    box(c, -u / 2 + u * .06, -u / 2 + u * .06, u * .88, u * .88, "#A6AABB", u * .09)
    poly(c, [(-u * .13, -u * .18), (u * .2, 0), (-u * .13, u * .18)], "#7A7E92")
    if silang > 0:
        d = u * .3
        for q, a, b in ((1, 0, .5), (-1, .5, 1)):
            v = cl((silang - a) / (b - a))
            if v > 0:
                line(c, [(-q * d, -d), (-q * d + 2 * q * d * v, -d + 2 * d * v)], "#D9432F", u * .13)
    if centang > 0:
        k = back(centang, 0, 1)
        el(c, u * .3, u * .3, u * .23 * k, u * .23 * k, "#2E8B57")
        if k > .5:
            line(c, [(u * .2, u * .3), (u * .28, u * .38), (u * .42, u * .21)], "#FFFFFF", u * .06)


def gambar(c, t, o):
    """Rows of grey boxes. Origin: the middle of the block."""
    n, m, u, d = int(o["kolom"]), int(o["baris"]), o["ukuran"], o["jarak"]
    N = n * m
    urut = list(range(N))
    random.Random(6).shuffle(urut)
    for i in range(N):
        x, y = (i % n - (n - 1) / 2) * d, (i // n - (m - 1) / 2) * d
        s = cl(o["silang"] * (N + 3) - urut[i], 0, 3) / 3 if o["silang"] else 0
        v = cl(o["centang"] * N - i)
        f = cl(o["jatuh"] * (N + 4) - urut[i], 0, 4) / 4 if o["jatuh"] else 0
        if f >= 1:
            continue
        c.save()
        c.translate(x, y + 1100 * f * f)
        c.rotate((-1) ** i * .9 * f)
        kotak(c, u, s, v, pilih=0 <= o["tuju"] < N and i == int(o["tuju"]))
        c.restore()
