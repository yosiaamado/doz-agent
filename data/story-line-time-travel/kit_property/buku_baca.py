from engine.gambar import *

OPSI = dict(warna="#7A4B8C", gelap="#5E3870", jari="", tutup=False)


def gambar(c, t, o):
    """A paperback. Open, seen from the reader's front: both covers. Origin: its centre."""
    a, b = o["warna"], o["gelap"]
    if o["tutup"]:
        box(c, -80, -104, 172, 220, "#000000", 8, .15)
        box(c, -80, -108, 166, 216, "#FFF9EC", 6)
        box(c, -86, -110, 166, 220, a, 8)
        box(c, -86, -110, 22, 220, b, 8)
        box(c, -44, -66, 100, 40, "#FFF9EC", 6)
        el(c, 6, 40, 30, 30, "#F0B429")
        return
    poly(c, [(-176, -112), (0, -96), (176, -112), (176, 112), (0, 128), (-176, 112)], "#FFF9EC")
    poly(c, [(0, -90), (-184, -106), (-184, 120), (0, 136)], b)
    poly(c, [(0, -90), (184, -106), (184, 120), (0, 136)], a)
    box(c, -10, -92, 20, 228, b, 5)
    poly(c, [(52, -62), (142, -70), (142, -30), (52, -24)], "#FFF9EC")
    el(c, 98, 46, 32, 32, "#F0B429")
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 190, 34 + i * 19), (q * (150 - (i % 3 == 1) * 6), 30 + i * 19)], o["jari"], 18)
