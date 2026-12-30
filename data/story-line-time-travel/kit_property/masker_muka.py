from engine.gambar import *

OPSI = dict(warna="#BFE0EE", gelap="#93C3D6")


def gambar(c, t, o):
    """A face mask over nose and mouth. Origin: the wearer's mouth (`nempel`), in the size of a head of radius 94."""
    for q in (-1, 1):
        line(c, [(q * 58, -24), (q * 90, -40)], "#FFFFFF", 6)
        line(c, [(q * 54, 22), (q * 84, 0)], "#FFFFFF", 6)
    c.new_path()
    c.move_to(-60, -30)
    c.curve_to(-30, -46, 30, -46, 60, -30)
    c.curve_to(66, 4, 52, 36, 0, 42)
    c.curve_to(-52, 36, -66, 4, -60, -30)
    c.close_path()
    col(c, o["warna"])
    c.fill()
    for y in (-14, 4, 21):
        line(c, [(-48 + abs(y) * .3, y), (48 - abs(y) * .3, y)], o["gelap"], 4)
