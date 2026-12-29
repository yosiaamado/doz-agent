from engine.gambar import *

OPSI = dict(nasi=1, jari="")


def gambar(c, t, o):
    """Spoon held at its handle. Origin: the hand; the bowl is 92 to the upper left."""
    line(c, [(10, 8), (-70, -56)], "#AEB6C5", 11)
    c.save()
    c.translate(-88, -70)
    c.rotate(.68)
    el(c, 0, 0, 30, 19, "#C3CAD6")
    if o["nasi"]:
        el(c, -2, -8, 25, 16, "#FFFFFF")
        el(c, 4, -14, 12, 7, "#C07A3E")
    c.restore()
    if o["jari"]:
        el(c, 0, 0, 25, 22, o["jari"])
