from engine.gambar import *

OPSI = {}


def gambar(c, t, o):
    line(c, [(-600 + i * 120, 290 + 70 * abs(sin(pi * (i - 3.33) / 20))) for i in range(28)], "#4A3A38", 4)
    for i, (warna, w, h) in enumerate((("#F07A3C", 120, 130), ("#FFF9EC", 150, 100), ("#3F7FBF", 110, 150),
                                       ("#D9A5C0", 140, 110))):
        x = 250 + i * 420
        c.save()
        c.translate(x, 290 + 70 * sin(pi * (x + 200) / 2400))
        c.rotate(.06 * sin(o["_t"] * 1.8 + i))
        box(c, -w / 2, 0, w, h, warna, 6)
        c.restore()
