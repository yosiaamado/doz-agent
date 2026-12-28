from engine.gambar import *

OPSI = dict(buka=1, warna="#E8743B", gelap="#C95A26")


def gambar(c, t, o):
    """The front of Bang Jaka's jacket held open: lining behind (draw it before the phone with `buka: 0`), flap in front.
    Origin: the middle of the flap's straight edge; 190 wide, 300 high."""
    if o["buka"] <= 0:  # the dark inside, where the thing is hidden
        box(c, -120, -140, 230, 300, "#6B3018", 30)
        return
    c.new_path()
    c.move_to(-16, -150)
    c.curve_to(30, -140, 130, -130, 150, -96)
    c.line_to(158, 168)
    c.line_to(-6, 172)
    c.curve_to(-34, 60, -34, -50, -16, -150)
    c.close_path()
    col(c, o["warna"])
    c.fill_preserve()
    c.save()
    c.clip()
    box(c, -60, 20, 260, 30, "#FFF3DB")
    c.restore()
    c.new_path()
    c.move_to(-16, -150)
    c.curve_to(-34, -50, -34, 60, -6, 172)
    garis(c, o["gelap"], 14)
