from engine.gambar import *

OPSI = dict(warna="#4E8FB8", gelap="#3B7196")


def gambar(c, t, o):
    """Plastic stall chair seen from the front. Origin: the middle of its seat, where a hip goes."""
    a, b = o["warna"], o["gelap"]
    for q in (-1, 1):
        line(c, [(q * 92, 14), (q * 112, 226)], b, 22)
    rr(c, -112, -232, 224, 236, 46)
    col(c, a)
    c.fill()
    for i in range(3):
        box(c, -62 + i * 48, -186, 28, 130, b, 14)
    box(c, -122, -14, 244, 40, a, 18)
    box(c, -122, 10, 244, 16, b, 8)
