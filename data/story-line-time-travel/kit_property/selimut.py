from engine.gambar import *

OPSI = dict(lebar=480, tinggi=190, warna="#D98E4A", warna2="#F0C27E", napas=1)


def gambar(c, t, o):
    """A blanket over someone lying on his side of the frame. Origin: the middle of its lower edge."""
    w, h = o["lebar"], o["tinggi"] + 7 * o["napas"] * sin(o["_t"] * 1.9)

    def bentuk():
        c.new_path()
        c.move_to(-w / 2, 0)
        c.curve_to(-w / 2 - 10, -h * .5, -w * .36, -h * .62, -w * .2, -h * .66)
        c.curve_to(0, -h * .74, w * .2, -h * 1.02, w * .4, -h)
        c.curve_to(w / 2 + 8, -h * .94, w / 2 + 14, -h * .3, w / 2, 0)
        c.close_path()

    bentuk()
    col(c, o["warna"])
    c.fill_preserve()
    c.save()
    c.clip()
    for i in range(-3, 5):
        box(c, i * 74 - 14, -300, 26, 320, o["warna2"], 0, .75)
    box(c, w / 2 - 46, -300, 70, 320, "#FFF3DB")
    box(c, -400, -26, 800, 40, "#000000", 0, .1)
    c.restore()
    c.new_path()
