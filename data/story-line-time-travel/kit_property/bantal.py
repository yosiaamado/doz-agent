from engine.gambar import *

OPSI = dict(warna="#F2A7B5", gelap="#D98797", jari="")


def gambar(c, t, o):
    """Cushion. Origin: its middle; 250 x 190."""
    c.new_path()
    c.move_to(-122, -88)
    c.curve_to(-60, -70, 60, -70, 122, -88)
    c.curve_to(104, -40, 104, 40, 122, 88)
    c.curve_to(60, 72, -60, 72, -122, 88)
    c.curve_to(-104, 40, -104, -40, -122, -88)
    c.close_path()
    col(c, o["warna"])
    c.fill()
    for i in range(5):
        el(c, -72 + i * 36, (-22, 24)[i % 2], 9, 9, "#FFF9EC")
    line(c, [(-108, 74), (0, 62), (108, 74)], o["gelap"], 9)
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 118, -34 + i * 23), (q * 84, -36 + i * 23)], o["jari"], 21)
