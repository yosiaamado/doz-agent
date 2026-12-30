from engine.gambar import *

OPSI = dict(asli="LAGI NAIK DAUN", jadi="LAGI MANJAT POHON", buka=1)


def gambar(c, t, o):
    """What was meant, and what the machine made of it. Origin: its middle; 940 x 440."""
    box(c, -462, -212, 940, 440, "#000000", 40, .2)
    box(c, -470, -220, 940, 440, "#FFF9EC", 40)
    text(c, "MAKSUDNYA", 0, -152, 44, "#8A7A70")
    text(c, str(o["asli"]), 0, -58, min(92, 92 * 850 / lebar_teks(c, str(o["asli"]), 92)), "#2E8453")
    box(c, -470, -14, 940, 234, "#F3EAD9", 40)
    box(c, -470, -14, 940, 60, "#F3EAD9")
    poly(c, [(-34, -26), (34, -26), (0, 12)], "#24304F")
    u = o["buka"]
    if u <= 0:
        for i in range(3):
            el(c, -50 + i * 50, 104 - 8 * sin(o["_t"] * 6 - i), 13, 13, "#C9B99A")
        return
    k = .6 + .4 * u
    c.save()
    c.translate(0, 104)
    c.scale(k, k)
    c.translate(0, -104)
    text(c, "JADINYA", 0, 74, 44, "#8A7A70", a=cl(u))
    text(c, str(o["jadi"]), 0, 168, min(92, 92 * 850 / lebar_teks(c, str(o["jadi"]), 92)), "#D9432F", a=cl(u))
    c.restore()
