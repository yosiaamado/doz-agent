from engine.gambar import *

OPSI = dict(warna="#8FC1A9", titik="#A9D4BE")


def lapis(o):
    def dinding(c):
        penuh(c, o["warna"])
        for i in range(-8, 32):
            for j in range(-9, 24):
                el(c, i * 84 + (j % 2) * 42, j * 84, 6, 6, o["titik"])
        grad(c, 0, 0, 1920, 1080, [(0, ("#FFF2B8", .35)), (1, ("#1E4A3E", .35))])
        penuh(c)

    return [dict(gambar=dinding)]
