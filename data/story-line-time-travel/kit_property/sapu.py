from engine.gambar import *

OPSI = dict(warna="#D9A441")


def gambar(c, t, o):
    """Broom. Origin: where the upper hand holds the stick; 380 down to the bristles."""
    line(c, [(0, -70), (0, 270)], "#8E5836", 14)
    box(c, -30, 262, 60, 26, "#C4515A", 8)
    poly(c, [(-28, 284), (28, 284), (62, 384), (-62, 384)], o["warna"])
    for i in range(6):
        line(c, [(-22 + i * 9, 290), (-46 + i * 18, 380)], "#B98230", 4)
