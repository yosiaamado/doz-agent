from engine.gambar import *

OPSI = dict(jadi=0, kolom=3, baris=4)
_IKON = ("#F07A3C", "#3FA66B", "#8FC7D8", "#F0B429")


def _hp(c, u, t, i):
    """u: 0 the app is there, up to .5 it shakes under a red cross, 1 it is gone."""
    box(c, -58, -108, 116, 216, "#23233A", 24)
    c.save()
    rr(c, -52, -102, 104, 204, 18)
    c.clip()
    box(c, -52, -102, 104, 204, "#FFF9EC")
    for k in range(4):
        box(c, -38 + k % 2 * 46, 38 + k // 2 * 30, 30, 22, _IKON[(k + i) % 4], 7)
    box(c, -34, -66, 68, 68, "#E3D6BD", 18)
    if u < 1:
        k = 1 - max(0, u - .6) / .4
        c.save()
        c.translate(0, -32)
        c.rotate(.16 * sin(t * 34 + i) * (u > .02))
        c.scale(k, k)
        box(c, -36, -36, 72, 72, "#7D5A9B", 19)
        poly(c, [(-13, -22), (24, 0), (-13, 22)], "#FFD84D")
        box(c, -24, -22, 7, 44, "#FFD84D", 3)
        c.restore()
        text(c, "TIKTUK", 0, 25, 19, "#7D5A9B", a=k)
        if u > .05:
            el(c, 34, -66, 17 * k, 17 * k, "#D9432F")
            for q in (-1, 1):
                line(c, [(34 - 7 * k, -66 - 7 * q * k), (34 + 7 * k, -66 + 7 * q * k)], "#FFFFFF", 5 * k)
    c.restore()
    box(c, -16, -96, 32, 9, "#15151F", 4)


def gambar(c, t, o):
    """Twelve phones; the app shakes and disappears from one after the other. Origin: the middle; about 980 x 1240."""
    n = int(o["kolom"] * o["baris"])
    urut = list(range(n))
    random.Random(5).shuffle(urut)
    for i in range(n):
        k = o["jadi"] * (n + 2.5) - urut[i]
        c.save()
        c.translate((i % o["kolom"] - (o["kolom"] - 1) / 2) * 320, (i // o["kolom"] - (o["baris"] - 1) / 2) * 306)
        c.scale(1.32, 1.32)
        _hp(c, cl(k / 2.5), o["_t"], i)
        c.restore()
