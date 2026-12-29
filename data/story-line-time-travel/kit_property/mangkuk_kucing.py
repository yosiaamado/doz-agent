from engine.gambar import *

OPSI = dict(penuh=1, jejak=0, ke=[330, -250], warna="#3FA6A0", gelap="#2E8780")


def _kaki(c, x, y, k):
    el(c, x, y, 13 * k, 9 * k, "#7A4B2E", .9)
    for i in range(4):
        el(c, x + (-15 + i * 10) * k, y - (11 + 4 * (i in (1, 2))) * k, 5 * k, 5 * k, "#7A4B2E", .9)


def gambar(c, t, o):
    """A cat's bowl, still full of milk coffee; wet paw prints walk away from it. Origin: its foot on the floor; 210 wide, 84 high."""
    dx, dy = o["ke"]
    n = 8
    for i in range(int(cl(o["jejak"]) * n + 1e-6)):
        u = (i + 1) / n
        _kaki(c, 90 + dx * u, 6 + dy * u + (16 if i % 2 else -8) * (1 - .5 * u), 1.25 - .5 * u)
    el(c, 0, 0, 122, 14, "#000000", .18)
    poly(c, [(-80, -78), (80, -78), (106, 0), (-106, 0)], o["warna"])
    poly(c, [(30, -78), (80, -78), (106, 0), (52, 0)], o["gelap"])
    el(c, 0, -78, 82, 17, o["gelap"])
    if o["penuh"]:
        el(c, 0, -76, 72, 12, "#A98A6C")
    el(c, -8, -36, 28, 14, "#FFF3DB")  # a fish
    poly(c, [(14, -36), (38, -52), (38, -20)], "#FFF3DB")
    el(c, -22, -39, 3.5, 3.5, TINTA)
