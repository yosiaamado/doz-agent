from engine.gambar import *

OPSI = dict(panjang=120, warna="#FFD84D", tepi="#2F2145", tambah=False)


def gambar(c, t, o):
    """An arrow to the right, or a plus. Origin: its centre."""
    p = o["panjang"] / 2
    garis_ = [[(-p, 0), (p, 0)], [(0, -p), (0, p)]] if o["tambah"] else [[(-p, 0), (p, 0)], [(p - 34, -34), (p, 0), (p - 34, 34)]]
    for w, h in ((38, o["tepi"]), (18, o["warna"])):
        for g in garis_:
            line(c, g, h, w)
