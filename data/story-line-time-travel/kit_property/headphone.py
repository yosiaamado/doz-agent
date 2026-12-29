from engine.gambar import *

OPSI = dict(buka=0, leher=False, warna="#2F3A5C", busa="#F0B429")


def _cangkir(c, x, y, o, q, a=0):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    box(c, -26, -46, 52, 92, "#1D2440", 24)
    box(c, -20 + q * 8, -40, 40, 80, o["warna"], 20)
    el(c, q * 10, 0, 12, 20, o["busa"])
    c.restore()


def gambar(c, t, o):
    """Big headphones over Dito's curls. Origin: the middle of the head."""
    if o["leher"]:  # hanging round the neck
        c.new_path()
        c.arc(0, 74, 92, .1, pi - .1)
        garis(c, o["warna"], 15)
        for q in (-1, 1):
            _cangkir(c, q * 88, 100, o, q, q * .5)
        return
    b = o["buka"]
    c.save()
    c.rotate(.1 * b)
    c.new_path()
    c.arc(0, -8, 124, pi + .1, 2 * pi - .1)
    garis(c, "#1D2440", 24)
    c.new_path()
    c.arc(0, -8, 124, pi + .1, 2 * pi - .1)
    garis(c, o["warna"], 15)
    _cangkir(c, -112, 14, o, -1)
    c.restore()
    _cangkir(c, 112 + 16 * b, 14 - 62 * b, o, 1, .55 * b)
