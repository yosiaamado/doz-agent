from engine.gambar import *

OPSI = dict(buka=0)


def gambar(c, t, o):
    """The slats of the big roller door of `gudang`, sliding up. World coordinates, so `posisi` stays [0, 0]."""
    n = 710 * cl(o["buka"])
    c.save()
    c.rectangle(460, 150, 1000, 710)
    c.clip()
    c.translate(0, -n)
    box(c, 460, -590, 1000, 1450, "#5E6979")
    for i in range(-18, 18):
        box(c, 460, 130 + i * 41, 1000, 36, "#8A95A3" if i % 2 else "#7F8B9A", 4)
    box(c, 460, 834, 1000, 26, "#48515F")
    box(c, 900, 800, 120, 16, "#3E4658", 8)
    c.restore()
