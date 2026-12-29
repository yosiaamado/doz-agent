from engine.gambar import *

OPSI = dict(teks="MI INSTAN", jari="")


def gambar(c, t, o):
    """One packet of instant noodles, no brand. Origin: its middle; 230 x 190."""
    box(c, -108, -88, 226, 188, "#000000", 14, .16)
    box(c, -113, -93, 226, 186, "#F0B429", 12)
    for y in (-93, 79):  # sealed edges
        box(c, -113, y, 226, 14, "#D98A2B", 4)
        for i in range(12):
            line(c, [(-104 + i * 19, y + 2), (-104 + i * 19, y + 12)], "#FFE08A", 3)
    box(c, -113, -66, 226, 52, "#D9432F")
    s = str(o["teks"])
    text(c, s, -12, -28, min(44, 44 * 176 / lebar_teks(c, s, 44)), "#FFF9EC")
    c.new_path()  # a bowl
    c.arc(0, 26, 62, 0, pi)
    c.close_path()
    col(c, "#FFFDF6")
    c.fill()
    el(c, 0, 26, 62, 16, "#FFE9A8")
    for i in range(5):
        c.new_path()
        c.arc(-36 + i * 18, 24, 11, pi, 2 * pi)
        garis(c, "#E0A030", 5)
    el(c, 22, 20, 13, 9, "#FFFFFF")
    el(c, 22, 20, 6, 5, "#E8743B")
    if o["jari"]:
        for i in range(4):
            line(c, [(126, 4 + i * 26), (88 - (i % 3 == 1) * 8, i * 26)], o["jari"], 26)
