from engine.gambar import *

OPSI = dict(teks="BELUM ADA", ukuran=54, warna="#D9432F", warna2="#FFF9EC")


def gambar(c, t, o):
    """A flat tag with a word on it, centred on the origin."""
    u = o["ukuran"]
    w = lebar_teks(c, str(o["teks"]), u) + u * 1.1
    box(c, -w / 2, -u * .82 + 7, w, u * 1.64, "#000000", u * .3, .2)
    box(c, -w / 2, -u * .82, w, u * 1.64, o["warna2"], u * .3)
    box(c, -w / 2 + u * .1, -u * .72, w - u * .2, u * 1.44, o["warna"], u * .24)
    w = text(c, str(o["teks"]), 0, u * .36, u, o["warna2"])
    o["_catat"]("label", -w / 2, -u * .5, w / 2, u * .5)
