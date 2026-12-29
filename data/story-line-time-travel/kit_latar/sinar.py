from engine.gambar import *

OPSI = dict(warna="#F6B23C", warna2="#F9C45F", putar=.05)


def lapis(o):
    def sinar(c):
        penuh(c, o["warna"])
        for i in range(0, 24, 2):
            a = i * pi / 12 + o["putar"] * o.get("_t", 0)
            poly(c, [(960, 480), (960 + 2600 * cos(a), 480 + 2600 * sin(a)),
                     (960 + 2600 * cos(a + pi / 12), 480 + 2600 * sin(a + pi / 12))], o["warna2"])
    return [dict(gambar=sinar)]
