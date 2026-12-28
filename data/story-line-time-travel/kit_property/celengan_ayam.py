from engine.gambar import *

OPSI = dict(kocok=0, koin=0, warna="#D9432F", gelap="#B0332A")


def gambar(c, t, o):
    """Red plastic hen with a coin slot in its back. Origin: its middle; about 330 wide, 320 high."""
    m, d = o["warna"], o["gelap"]
    if o["kocok"]:
        c.rotate(.16 * o["kocok"] * sin(o["_t"] * 26))
        c.translate(0, -8 * o["kocok"] * abs(sin(o["_t"] * 26)))
    if o["koin"] > 0:  # a coin on its way into the slot
        y = lerp(-250, -112, cl(o["koin"]))
        c.save()
        c.rectangle(-200, -400, 420, 292)
        c.clip()
        el(c, 34, y, 34, 34, "#C98F2B")
        el(c, 34, y, 26, 26, "#FFD84D")
        c.restore()
    box(c, -70, 118, 150, 34, "#F0B429", 14)  # foot
    poly(c, [(108, -20), (196, -118), (206, -50), (190, 0), (150, 60)], d)  # tail
    poly(c, [(104, -10), (164, -112), (182, -50), (150, 40)], "#F0B429")
    el(c, 14, 28, 146, 104, m)
    c.new_path()  # neck and head, left
    c.move_to(-122, 40)
    c.curve_to(-150, -70, -128, -132, -84, -136)
    c.curve_to(-40, -136, -30, -90, 10, -62)
    c.line_to(20, 40)
    c.close_path()
    col(c, m)
    c.fill()
    for x, y, r in ((-112, -138, 17), (-90, -154, 20), (-64, -144, 17)):  # comb
        el(c, x, y, r, r, "#F0B429")
    poly(c, [(-128, -104), (-172, -88), (-128, -74)], "#F6C945")
    el(c, -122, -58, 12, 18, "#F0B429")
    el(c, -94, -100, 13, 15, "#FFFFFF")
    el(c, -97, -99, 7, 9, TINTA)
    c.new_path()  # wing
    c.move_to(-34, 6)
    c.curve_to(0, 96, 92, 88, 118, 14)
    c.curve_to(70, 34, 10, 26, -34, 6)
    col(c, d)
    c.fill()
    for i in range(3):
        line(c, [(6 + i * 30, 34), (18 + i * 28, 60)], "#F0B429", 7)
    box(c, 2, -82, 66, 13, TINTA, 6)  # the slot
    el(c, 34, -58, 40, 12, "#FFFFFF", .16)
