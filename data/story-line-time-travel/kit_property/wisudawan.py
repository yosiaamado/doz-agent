from engine.gambar import *

OPSI = dict(kulit="#C98A5B", rambut=TINTA, panjang=False, selempang="#F0B429", toga="#2B2E42")


def gambar(c, t, o):
    """Seen from behind: cap, neck, gown. Origin between the shoulders."""
    y = 5 * abs(sin(o["_t"] * 4.2))
    c.translate(0, -y)
    line(c, [(0, -60), (0, 10)], o["kulit"], 62)
    c.new_path()
    c.move_to(-60, -8)
    c.curve_to(-150, 6, -168, 60, -176, 150)
    c.line_to(-206, 900)
    c.line_to(206, 900)
    c.line_to(176, 150)
    c.curve_to(168, 60, 150, 6, 60, -8)
    c.close_path()
    col(c, o["toga"])
    c.fill()
    for q in (-1, 1):
        line(c, [(q * 118, 130), (q * 132, 900)], "#1F2232", 9)
    poly(c, [(-78, -6), (78, -6), (0, 150)], o["selempang"])
    poly(c, [(-50, -6), (50, -6), (0, 104)], o["toga"])
    if o["panjang"]:
        box(c, -84, -150, 168, 210, o["rambut"], 60)
    for q in (-1, 1):
        el(c, q * 88, -112, 14, 20, o["kulit"])
    el(c, 0, -120, 90, 84, o["rambut"])
    box(c, -82, -196, 164, 62, "#26283A", 18)
    poly(c, [(-144, -200), (0, -244), (144, -200), (0, -156)], "#33364C")
    poly(c, [(-144, -200), (0, -156), (144, -200), (144, -190), (0, -146), (-144, -190)], "#1D1F2E")
    line(c, [(0, -202), (-104, -188), (-108, -120)], o["selempang"], 6)
