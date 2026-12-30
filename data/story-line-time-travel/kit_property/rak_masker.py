from engine.gambar import *

OPSI = dict(teks="MASKER\nHABIS", kosong=True)


def gambar(c, t, o):
    """A store shelf, empty but for one open box, with a note on it. Origin: the middle of its foot; 330 x 560."""
    el(c, 0, 4, 190, 16, "#000000", .14)
    box(c, -165, -560, 330, 560, "#B9C9C1", 10)
    for r in range(4):
        box(c, -150, -546 + r * 136, 300, 122, "#E9F1ED", 4)
        box(c, -150, -546 + r * 136, 300, 22, "#000000", 4, .06)
    poly(c, [(40, -152), (126, -152), (134, -198), (32, -198)], "#8FC7D8")  # an empty box, lid up
    box(c, 40, -166, 86, 28, "#6FA8BC")
    c.save()
    c.translate(-4, -356)
    c.rotate(-.04)
    box(c, -132, -92, 270, 196, "#000000", 6, .16)
    box(c, -136, -98, 270, 196, "#FFFFFF", 6)
    for i, s in enumerate(str(o["teks"]).split("\n")):
        text(c, s, 0, -14 + i * 76, min(70, 70 * 236 / lebar_teks(c, s, 70)), "#D9432F" if i else "#24304F")
    box(c, -36, -112, 72, 26, "#F5E6A8", 0, .9)
    c.restore()
