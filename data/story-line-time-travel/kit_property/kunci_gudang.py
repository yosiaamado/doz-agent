from engine.gambar import *

OPSI = dict(teks="GUDANG")


def gambar(c, t, o):
    """A door key on a ring with a tag. Origin: the ring, where the fingers hold it; the rest hangs down."""
    c.new_path()
    c.arc(0, 0, 26, 0, 2 * pi)
    garis(c, "#8A93A5", 8)
    c.save()
    c.rotate(.3)
    line(c, [(0, 26), (0, 128)], "#D99E25", 16)
    for y, w in ((92, 30), (118, 38)):
        line(c, [(0, y), (w, y)], "#D99E25", 14)
    el(c, 0, 48, 28, 28, "#F0B429")
    el(c, 0, 48, 11, 11, "#A9741F")
    c.restore()
    c.save()
    c.translate(16, 22)
    c.rotate(-.32)
    w = lebar_teks(c, str(o["teks"]), 34) + 34
    box(c, 0, 4, w, 58, "#D9432F", 10)
    text(c, str(o["teks"]), w / 2 + 4, 46, 34, "#FFF9EC")
    c.restore()
