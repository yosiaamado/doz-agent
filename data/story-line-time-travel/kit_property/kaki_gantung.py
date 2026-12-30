from engine.gambar import *

OPSI = dict(warna="#3E5077", gelap="#33436A", sepatu="#F4EEDF", ayun=1, w=74)


def gambar(c, t, o):
    """Legs of someone sitting on a branch, facing us: thighs towards us, shins hanging free. Origin: the hip."""
    k = o["w"] / 74
    box(c, -76 * k, -14, 152 * k, 46, o["gelap"], 22)
    for q in (-1, 1):
        a = 9 * o["ayun"] * sin(o["_t"] * 2.1 + q)
        line(c, [(q * 46 * k, 50), (q * 46 * k + a, 158)], o["gelap"], 42 * k)
        line(c, [(q * 38 * k, 10), (q * 46 * k, 42)], o["warna"], 58 * k)
        el(c, q * 48 * k + a, 178, 30 * k, 17, o["sepatu"])
        el(c, q * 48 * k + a, 185, 30 * k, 9, "#000000", .12)
