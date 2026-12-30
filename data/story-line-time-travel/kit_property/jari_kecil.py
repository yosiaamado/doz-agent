from engine.gambar import *

OPSI = dict(kulit="#D99A68", bayang="#BC7D4E")


def gambar(c, t, o):
    """Four small fingers over the edge of a phone seen from behind. Origin: the hand."""
    for i in range(4):
        line(c, [(-32, -22 + i * 15), (-12, -24 + i * 15)], o["bayang"], 15)
        line(c, [(-33, -24 + i * 15), (-13, -26 + i * 15)], o["kulit"], 13)
