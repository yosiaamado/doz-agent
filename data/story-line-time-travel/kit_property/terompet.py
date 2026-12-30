from engine.gambar import *

OPSI = dict(warna="#3F7FBF", warna2="#FFD84D", jari="")


def gambar(c, t, o):
    """Paper party horn pointing right. Origin: where the hand holds it; 190 long."""
    poly(c, [(-60, -7), (24, -15), (24, 15), (-60, 7)], o["warna2"])
    box(c, -74, -9, 20, 18, "#FFF9EC", 5)
    poly(c, [(20, -16), (112, -48), (112, 48), (20, 16)], o["warna"])
    for i in range(3):
        x = 40 + i * 24
        a = 16 + 32 * (x - 20) / 92
        line(c, [(x, -a + 5), (x + 6, a - 3)], o["warna2"], 7)
    el(c, 112, 0, 14, 48, "#24304F")
    el(c, 112, 0, 8, 38, "#141C33")
    for i in range(6):
        y = -40 + i * 16
        line(c, [(114, y), (132, y + (5 if i % 2 else -5))], ("#D9432F", "#FFD84D", "#57A96C")[i % 3], 7)
    if o["jari"]:
        for i in range(3):
            line(c, [(-22 + i * 19, -15), (-22 + i * 19, 13)], o["jari"], 17)
