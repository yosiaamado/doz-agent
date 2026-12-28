from engine.gambar import *

OPSI = dict(teks="BOHONG", ukuran=120, warna="#D9432F", turun=1)


def gambar(c, t, o):
    """A rubber stamp's mark coming down on the picture. Origin: its centre."""
    u = cl(o["turun"])
    if u <= 0:
        return
    k = lerp(1.7, 1, u * u)
    c.scale(k, k)
    uk, s = o["ukuran"], str(o["teks"])
    w, h = lebar_teks(c, s, uk) + uk * .8, uk * 1.5
    a = min(1, u * 1.6)
    box(c, -w / 2 - 6, -h / 2 - 6, w + 12, h + 12, "#FFF9EC", uk * .24, .94 * a)
    for d, tebal in ((0, uk * .09), (uk * .13, uk * .035)):
        rr(c, -w / 2 + d + 5, -h / 2 + d + 5, w - 2 * d - 10, h - 2 * d - 10, uk * .18)
        garis(c, o["warna"], tebal, a)
    text(c, s, 0, uk * .35, uk, o["warna"], a=a)
    for i in range(7):  # where the ink did not take
        x, y = w * .42 * sin(i * 2.3), h * .32 * cos(i * 3.1)
        line(c, [(x - 16, y + 5), (x + 16, y - 5)], "#FFF9EC", 5, .8 * a)
    o["_catat"]("cap", -w / 2, -h / 2, w / 2, h / 2)
