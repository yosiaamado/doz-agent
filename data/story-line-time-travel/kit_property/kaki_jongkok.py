from engine.gambar import *

OPSI = dict(warna="#3E5077", gelap="#33436A", sepatu="#3B2A2A")


def gambar(c, t, o):
    """Squatting legs seen from the front: knees wide, shoes on the ground 118 below the hip."""
    el(c, 0, 124, 130, 16, "#000000", .16)
    for q in (-1, 1):
        line(c, [(q * 30, 14), (q * 104, 4)], o["gelap"], 74)
        line(c, [(q * 104, 8), (q * 84, 92)], o["warna"], 62)
        el(c, q * 106, 0, 40, 38, o["warna"])
        el(c, q * 92, 110, 48, 20, o["sepatu"])
