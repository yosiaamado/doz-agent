from engine.gambar import *

OPSI = dict(warna="#8E5836", gelap="#6E4229", tali=150, jari="")


def gambar(c, t, o):
    """Shoulder bag. Origin: the top of its strap, where the hand holds it; with `tali: 0` the top of the flap."""
    s = o["tali"]
    if s:
        c.new_path()
        c.move_to(-72, s + 14)
        c.curve_to(-60, s * .3, -16, 0, 0, 0)
        c.curve_to(16, 0, 60, s * .3, 72, s + 14)
        garis(c, o["gelap"], 13)
    else:  # held close: only the handle shows
        c.new_path()
        c.arc(0, 4, 44, pi, 2 * pi)
        garis(c, o["gelap"], 13)
    box(c, -98, s + 8, 204, 150, "#000000", 22, .15)
    box(c, -102, s, 204, 150, o["warna"], 22)
    box(c, -102, s, 204, 84, o["gelap"], 22)
    box(c, -102, s, 204, 72, o["warna"], 22)
    box(c, -102, s + 84, 204, 8, "#000000", 4, .16)
    box(c, -17, s + 56, 34, 40, "#F0B429", 7)
    box(c, -7, s + 70, 14, 14, o["gelap"], 4)
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 112, s + 46 + i * 22), (q * 74, s + 42 + i * 22)], o["jari"], 20)
