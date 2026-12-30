from engine.gambar import *

OPSI = dict(jumlah=0, tinggi=1500)


def karung(c, i=0):
    """One sack, about 200 wide. Origin: the middle of its bottom."""
    a, b = (("#D9B77A", "#BF9A5C"), ("#CFAE74", "#B59054"))[i % 2]
    el(c, 0, -2, 104, 14, "#000000", .18)
    c.new_path()
    c.move_to(-34, -166)
    c.curve_to(-120, -120, -126, 0, -80, 0)
    c.line_to(80, 0)
    c.curve_to(126, 0, 120, -120, 34, -166)
    c.close_path()
    col(c, a)
    c.fill()
    poly(c, [(30, -160), (84, -112), (104, -40), (80, 0), (44, 0), (62, -70)], b)
    poly(c, [(-34, -166), (-58, -206), (-20, -194), (0, -212), (22, -194), (58, -206), (34, -166)], a)
    line(c, [(-36, -166), (36, -166)], "#8E3B2E", 14)
    text(c, "Rp", 0, -52, 76, "#2E8453")


def gambar(c, t, o):
    """Money sacks that drop from above and pile up: `jumlah` 2.5 is two on the floor, the third halfway. Origin: the floor, middle of the pile."""
    n = o["jumlah"]
    lebar = (6, 5, 6, 5, 6, 5)
    urut = []
    for b, k in enumerate(lebar):
        for j in sorted(range(k), key=lambda j: (j * 5 + 2) % k):
            urut.append(((j - (k - 1) / 2) * 176, -b * 128))
    for i, (x, y) in list(enumerate(urut))[:int(n) + 1]:
        u = cl(n - i)
        if u <= 0:
            continue
        c.save()
        c.translate(x, y - o["tinggi"] * (1 - min(1, u * 1.15) ** 2))
        c.rotate(.05 * (i % 3 - 1))
        karung(c, i)
        c.restore()
