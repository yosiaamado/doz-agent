from engine.gambar import *

OPSI = dict(kulit="#D99A68", bayang="#BC7D4E", arah="kanan")


def gambar(c, t, o):
    """A raised hand with only the little finger up: "janji". Origin: the wrist; palm to us, 150 high."""
    c.scale(-1 if o["arah"] == "kiri" else 1, 1)
    k, b = o["kulit"], o["bayang"]
    line(c, [(0, 10), (0, -30)], k, 44)
    line(c, [(36, -70), (46, -148)], k, 24)  # the little finger
    box(c, -48, -100, 98, 84, k, 32)
    for i in range(3):  # the others folded over the palm
        line(c, [(-34 + i * 24, -92), (-34 + i * 24, -58)], k, 25)
        line(c, [(-22 + i * 24, -90), (-22 + i * 24, -60)], b, 3)
        el(c, -34 + i * 24, -50, 11, 7, b, .5)
    line(c, [(-44, -38), (4, -46)], k, 25)
    line(c, [(-40, -25), (6, -33)], b, 3)
