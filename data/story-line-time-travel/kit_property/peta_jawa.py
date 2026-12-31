from engine.gambar import *

OPSI = dict(rusak=0, ganti=0, judul="", jumlah=54)
_PULAU = [(-470, -40), (-440, -78), (-392, -70), (-350, -96), (-300, -58), (-236, -52), (-170, -40), (-110, -58), (-70, -30), (-10, -34), (40, -74), (92, -62), (110, -24), (170, -18),
          (232, -30), (262, 2), (322, 12), (392, 6), (452, 28), (470, 72), (424, 92), (350, 82), (280, 88), (200, 76), (120, 80), (40, 60), (-40, 62), (-120, 42), (-200, 44), (-280, 16), (-360, 10), (-430, -4)]


def _dalam(x, y):
    n, r = len(_PULAU), False
    for i in range(n):
        (x0, y0), (x1, y1) = _PULAU[i], _PULAU[i - 1]
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            r = not r
    return r


def _titik(n):
    r, p = random.Random(8), []
    for _ in range(9000):
        x, y = r.uniform(-450, 450), r.uniform(-90, 90)
        if _dalam(x, y) and _dalam(x + 14, y) and _dalam(x - 14, y) and all((x - a) ** 2 + (y - b) ** 2 > 32 ** 2 for a, b in p):
            p.append((x, y))
            if len(p) == n:
                break
    return p


_T = _titik(54)


def gambar(c, t, o):
    """Java on a card, its fields as dots: brown ones appear, then turn green one by one. Origin: the middle; 1000 x 420."""
    box(c, -500, -196, 1000, 420, "#000000", 28, .2)
    box(c, -500, -206, 1000, 420, "#8CC7DA", 28)
    for i in range(6):
        line(c, [(-440 + i * 160, 150 + (i % 2) * 26), (-400 + i * 160, 142 + (i % 2) * 26), (-360 + i * 160, 150 + (i % 2) * 26)], "#FFFFFF", 6, .5)
    for d, w in ((10, "#5F9FB4"), (0, "#F3E3B4")):
        c.save()
        c.translate(0, d - 6)
        poly(c, _PULAU, w)
        c.restore()
    n = min(int(o["jumlah"]), len(_T))
    for i in range(n):
        x, y = _T[i]
        u = cl(o["rusak"] * n - i)
        if u <= .02:
            continue
        g = cl(o["ganti"] * n - i)
        s = max(.05, u) * (1 + .5 * sin(pi * g))
        el(c, x, y - 6, 15 * s, 15 * s, "#FFF9EC")
        el(c, x, y - 6, 12 * s, 12 * s, "#3E9E4E" if g > .5 else "#8A5A2B")
    if o["judul"]:
        text(c, str(o["judul"]), 0, -140, 50, "#24304F")
