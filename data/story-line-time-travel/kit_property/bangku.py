from engine.gambar import *

OPSI = dict(warna="#D9574A", gelap="#B5443A")


def gambar(c, t, o):
    """Low plastic stool, the kind people bring to a queue. Origin: the middle of its seat; the floor is 226 lower, as for `kaki_duduk`."""
    for q in (-1, 1):
        poly(c, [(q * 66, 34), (q * 92, 34), (q * 112, 226), (q * 80, 226)], o["gelap"])
    box(c, -84, 120, 168, 16, o["gelap"], 5)
    box(c, -104, 18, 208, 34, o["warna"], 14)
    box(c, -104, 40, 208, 12, o["gelap"], 6)
