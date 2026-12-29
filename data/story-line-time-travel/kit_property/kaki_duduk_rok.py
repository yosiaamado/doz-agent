from engine.gambar import *

OPSI = dict(warna="#BC6480", gelap="#A04F6A", kulit="#E3A877", sandal="#7A4B34")


def gambar(c, t, o):
    """Lap and legs of a woman in a long skirt on a chair, facing us. Origin: the hip; the floor is 226 lower."""
    el(c, 0, 226, 118, 13, "#000000", .16)
    for q in (-1, 1):
        line(c, [(q * 34, 150), (q * 34, 204)], o["kulit"], 28)
        el(c, q * 38, 216, 34, 15, o["sandal"])
        el(c, q * 37, 208, 26, 13, o["kulit"])
        line(c, [(q * 37 - 24, 212), (q * 37, 200), (q * 37 + 24, 212)], o["sandal"], 9)
    c.new_path()
    c.move_to(-92, 40)
    c.curve_to(-86, 110, -80, 150, -84, 182)
    c.curve_to(-40, 194, 40, 194, 84, 182)
    c.curve_to(80, 150, 86, 110, 92, 40)
    c.close_path()
    col(c, o["gelap"])
    c.fill()
    box(c, -100, -22, 200, 92, o["warna"], 40)
    line(c, [(-4, 40), (-8, 168)], "#000000", 6, .14)
    line(c, [(0, 0), (-4, 58)], "#000000", 6, .1)
