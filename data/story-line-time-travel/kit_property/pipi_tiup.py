from engine.gambar import *

OPSI = dict(isi_udara=1, kulit="#D99A68", bayang="#BC7D4E")


def gambar(c, t, o):
    """Cheeks full of air, about to blow out a candle. Origin: the mouth."""
    u = o["isi_udara"]
    if u <= .02:
        return
    el(c, 0, 6, 48, 20, o["kulit"])
    for q in (-1, 1):
        el(c, q * 54, 13, 28 + 14 * u, 22 + 11 * u, o["bayang"])
        el(c, q * 53, 10, 27 + 14 * u, 21 + 10 * u, o["kulit"])
        el(c, q * 60, 6, 17, 11, "#E8604C", .4)
    el(c, 0, 4, 9, 10, "#6B2B3A")
