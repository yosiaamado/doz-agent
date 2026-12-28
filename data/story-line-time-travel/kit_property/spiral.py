from engine.gambar import *

OPSI = dict(jari=44, warna="#D9432F", laju=1)


def gambar(c, t, o):
    """A small turning spiral: dizzy, or 'he has lost it'. Origin: its centre."""
    c.rotate(o["_t"] * 5 * o["laju"])
    c.new_path()
    for i in range(61):
        a = i / 60 * 4.6 * pi
        r = o["jari"] * i / 60
        c.line_to(r * cos(a), r * sin(a))
    garis(c, o["warna"], o["jari"] * .17)
