from engine.gambar import *

OPSI = dict(jam="22:47", meja=True)


def gambar(c, t, o):
    if o["meja"]:
        box(c, -100, 98, 200, 24, "#4A3A54", 6)
        box(c, -80, 118, 22, 150, "#39304A")
        box(c, 58, 118, 22, 150, "#39304A")
    glow(c, 0, 43, 230, "#FF7A5C", .35)
    box(c, -84, 0, 168, 98, "#171326", 18)
    text(c, o["jam"], 0, 66, 46, "#FF8A5C")
