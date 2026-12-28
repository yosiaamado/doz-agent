from engine.gambar import *

OPSI = dict(warna="#3F5E8C")


def gambar(c, t, o):
    """Ballpoint pen; its tip is the origin, it leans to the upper right."""
    line(c, [(0, 0), (9, -14)], "#3A2F38", 6)
    line(c, [(9, -14), (52, -86)], o["warna"], 15)
    line(c, [(40, -66), (52, -86)], "#FFF9EC", 15)
