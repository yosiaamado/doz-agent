from engine.gambar import *

OPSI = dict(warna="#2F8078", manset="#276D66", lebar=190, jari="", bayang="#BC7D4E")


def gambar(c, t, o):
    """The end of a sleeve, close by. Origin: the edge of its cuff; the sleeve runs down from there (same `putar` as `tangan` `punggung`)."""
    w = o["lebar"]
    box(c, -w / 2, 20, w, 1700, o["warna"], 10)
    box(c, w * .2, 20, w * .3, 1700, "#000000", 0, .14)
    for i in range(3):
        c.new_path()
        c.move_to(-w * .42, 130 + i * 62)
        c.curve_to(-w * .1, 160 + i * 62, w * .1, 104 + i * 62, w * .4, 140 + i * 62)
        garis(c, o["manset"], 6)
    box(c, -w * .54, 0, w * 1.08, 62, o["manset"], 18)
    for i in range(7):
        x = -w * .42 + i * w * .14
        line(c, [(x, 14), (x, 48)], "#000000", 3, .14)
    if o["jari"]:  # the other hand pulls it: fingers over the cuff from the right
        k, b = o["jari"], o["bayang"]
        line(c, [(w * .7, 90), (w * 2.1, 40)], k, 118)
        for i in range(4):
            y = 2 + i * 34
            line(c, [(w * .82, y + 14), (w * .2 + (i % 3 == 0) * 10, y + 2)], b, 42)
            line(c, [(w * .82, y + 14), (w * .2 + (i % 3 == 0) * 10, y)], k, 37)
        el(c, w * .8, 62, 56, 74, k)
