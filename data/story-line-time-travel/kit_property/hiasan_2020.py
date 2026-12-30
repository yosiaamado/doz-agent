from engine.gambar import *

OPSI = dict(teks="2020", lebar=900)
_W = ("#D9432F", "#FFD84D", "#57A96C", "#3F7FBF")


def gambar(c, t, o):
    """Party decoration on a wall: a string of flags and gold balloon digits. Origin: the middle of the digits."""
    L, q = o["lebar"], o["_t"]
    for b in range(2):
        p = [(-L / 2 + L * i / 16, -190 + b * 26 + (60 - b * 20) * sin(pi * i / 16)) for i in range(17)]
        line(c, p, "#FFF9EC", 4)
        for i in range(1, 16):
            x, y = p[i]
            poly(c, [(x - 22, y), (x + 22, y), (x + 3 * sin(q * 2 + i), y + 42)], _W[(i + b) % 4])
    s = str(o["teks"])
    for i, h in enumerate(s):
        x = (i - (len(s) - 1) / 2) * 148
        y = 5 * sin(q * 1.6 + i)
        line(c, [(x, 60 + y), (x + 6, 150)], "#FFF9EC", 3)
        text(c, h, x + 5, 78 + y, 220, "#B9811B", tepi="#B9811B", tebal_tepi=26)
        text(c, h, x, 72 + y, 220, "#FFC93C", tepi="#FFC93C", tebal_tepi=20)
        el(c, x - 26, -36 + y, 9, 22, "#FFF3C4", .8)
