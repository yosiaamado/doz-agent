from engine.gambar import *

OPSI = dict(tinggi=330)


def gambar(c, t, o):
    """Microphone on a stand. Origin: the microphone's head; the foot is `tinggi` lower."""
    h = o["tinggi"]
    el(c, 0, h, 74, 13, "#23262F")
    line(c, [(0, h - 4), (0, 40)], "#3A3F4E", 11)
    poly(c, [(-17, 8), (17, 8), (9, 74), (-9, 74)], "#23262F")
    el(c, 0, 0, 25, 28, "#8A93A5")
    for q in (-9, 0, 9):
        line(c, [(q, -20), (q, 20)], "#5B6275", 3)
    line(c, [(-23, 4), (23, 4)], "#5B6275", 5)
