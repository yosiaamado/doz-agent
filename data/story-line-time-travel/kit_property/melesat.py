from engine.gambar import *

OPSI = dict(tahun=[], jarak=1.9, laju=1, garis=46)


def gambar(c, t, o):
    """Light and years rushing out of the bright centre, past the viewer."""
    r, q = random.Random(9), o["_t"] * o["laju"]
    for i in range(int(o["garis"])):
        a, mula, cepat = r.random() * 2 * pi, r.random(), .5 + .5 * r.random()
        u = (mula + q * cepat * .8) % 1
        d = 90 + 1500 * u ** 2.4
        p = 14 + 330 * u ** 2
        line(c, [(d * cos(a), d * sin(a)), ((d + p) * cos(a), (d + p) * sin(a))],
             ("#6FE3FF", "#B79BFF", "#FFFFFF")[i % 3], 2 + 9 * u ** 2, min(1, u * 5) * .8)
    n = len(o["tahun"])
    for i in reversed(range(n)):
        u = (q - i * o["jarak"]) / 2.6 + .25
        if not 0 < u < 1:
            continue
        a, d = (-2.2, -.75, -2.5, -.5, -2.0, -1.0)[i % 6], 40 + 820 * u ** 2.2
        c.save()
        c.translate(d * cos(a), d * sin(a) * 1.1)
        c.rotate(.12 * (-1) ** i)
        text(c, str(o["tahun"][i]), 0, 0, 34 + 230 * u ** 2, "#FFE08A", tepi="#2A2064", tebal_tepi=6 + 18 * u ** 2,
             a=min(1, u * 6, (1 - u) * 6))
        c.restore()
