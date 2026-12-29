from engine.gambar import *

OPSI = dict()


def gambar(c, t, o):
    """Three grains of rice on a cheek. Origin: the mouth."""
    for x, y, a in ((46, -4, .5), (58, 8, -.6), (40, 12, 1.2)):
        c.save()
        c.translate(x, y)
        c.rotate(a)
        el(c, 0, 1.5, 9, 6, "#8E5836", .35)
        el(c, 0, 0, 9, 5.5, "#FFFFFF")
        c.restore()
