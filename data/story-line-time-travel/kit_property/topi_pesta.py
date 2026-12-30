from engine.gambar import *

OPSI = dict(warna="#D9432F", warna2="#FFD84D")


def gambar(c, t, o):
    """Paper party hat. Origin: the middle of its rim; 104 wide, 150 high with the pompom."""
    c.save()
    c.new_path()
    c.move_to(-52, 0)
    c.curve_to(-26, 15, 26, 15, 52, 0)
    c.line_to(0, -128)
    c.close_path()
    col(c, o["warna"])
    c.fill_preserve()
    c.clip()
    for i in range(4):
        line(c, [(-80, -4 - i * 38), (80, -40 - i * 38)], o["warna2"], 11)
    box(c, 14, -140, 60, 170, "#000000", 0, .1)
    c.restore()
    for i in range(7):
        a = i * 2 * pi / 7
        el(c, 12 * cos(a), -130 + 12 * sin(a), 10, 10, o["warna2"])
    el(c, 0, -130, 11, 11, "#FFF3C4")
