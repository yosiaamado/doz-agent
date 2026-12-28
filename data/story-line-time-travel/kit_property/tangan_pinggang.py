from engine.gambar import *

OPSI = dict(kulit="#C08457", lengan="#A92E63", tinggi=262, lebar=88, sisi="dua")


def gambar(c, t, o):
    """Arms akimbo: elbows out, fists on the hips. Origin: the hip of the character it belongs to."""
    c.translate(0, -o["tinggi"])
    w = o["lebar"]
    for q in (-1, 1):
        if (o["sisi"], q) in (("kiri", 1), ("kanan", -1)):
            continue
        s, e, h = (q * w * .92, 36), (q * w * 1.98, 122), (q * w * 1.02, 186)
        line(c, [s, e, h], o["kulit"], w * .4)
        line(c, [s, (lerp(s[0], e[0], .62), lerp(s[1], e[1], .62))], o["lengan"], w * .6)
        for i in range(4):  # fingers forward, on the dress
            line(c, [(h[0] - q * 2, h[1] - 14 + i * 11), (h[0] - q * (30 - 4 * abs(i - 1)), h[1] - 8 + i * 12)], o["kulit"], 13)
        el(c, h[0] + q * 2, h[1] + 3, w * .27, w * .29, o["kulit"])
