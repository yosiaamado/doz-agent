from engine.gambar import *

OPSI = dict(warna="#FFD84D", maju=0, jari=170)


def gambar(c, t, o):
    """One firework seen from far: `maju` 0 to 1 opens it and lets it fall. Origin: its centre."""
    u = o["maju"]
    if not 0 < u < 1:
        return
    r, a = o["jari"] * (1 - (1 - u) ** 3), min(1, 2.4 * (1 - u))
    glow(c, 0, 0, o["jari"] * 1.7, o["warna"], .5 * a)
    for j, (k, w) in enumerate(((1, o["warna"]), (.6, "#FFF9EC"))):
        for i in range(14 - j * 5):
            q = i * 2 * pi / (14 - j * 5) + j * .3
            x, y = cos(q), sin(q)
            jatuh = 46 * u * u
            line(c, [(x * r * k * .66, y * r * k * .66 + jatuh * .6), (x * r * k, y * r * k + jatuh)], w, 7 - 2 * j, a)
            el(c, x * r * k, y * r * k + jatuh, 7, 7, w, a)
