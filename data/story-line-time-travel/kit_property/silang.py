from engine.gambar import *

OPSI = dict(jadi=1, ukuran=150, warna="#D9432F", tebal=44)


def gambar(c, t, o):
    """A big red cross, drawn in two strokes. Origin: its middle."""
    r, j = o["ukuran"], o["jadi"]
    for i, q in enumerate((1, -1)):
        u = cl(j * 2 - i)
        if u > 0:
            a, b = (-r, -r * q), (lerp(-r, r, u), lerp(-r * q, r * q, u))
            line(c, [a, b], "#FFFFFF", o["tebal"] + 20)
            line(c, [a, b], o["warna"], o["tebal"])
    if j >= 1:
        line(c, [(-r, -r), (r, r)], o["warna"], o["tebal"])
