from engine.gambar import *

OPSI = dict(kuat=.8, x=540, y=860, warna="#FFF7DC", sinar=1)


def gambar(c, t, o):
    k = o["kuat"]
    if k <= 0:
        return
    sf = c.get_target()
    W, H = sf.get_width(), sf.get_height()
    c.identity_matrix()
    col(c, o["warna"], min(1, k) ** 1.4)
    c.paint()
    s = H / 1920
    c.translate((W - 1080 * s) / 2 + o["x"] * s, o["y"] * s)
    c.scale(s, s)
    for i in range(14 if o["sinar"] else 0):
        a = i * 2 * pi / 14 + o["_t"] * .12
        b = .1 + .05 * (i % 3)
        poly(c, [(0, 0), (1900 * cos(a - b), 1900 * sin(a - b)), (1900 * cos(a + b), 1900 * sin(a + b))], "#FFFFFF", .16 * k)
    glow(c, 0, 0, 1500, "#FFFFFF", min(1, k * .95))
