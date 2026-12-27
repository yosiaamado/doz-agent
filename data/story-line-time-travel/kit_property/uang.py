from engine.gambar import *

OPSI = dict(jumlah=5)


def gambar(c, t, o):
    n = int(o["jumlah"])
    for i in range(n):
        x, y = 7 * sin(i * 2.1), -i * 30
        box(c, x - 105, y - 34, 210, 34, "#C4515A", 6)
        box(c, x - 105, y - 10, 210, 10, "#A53F49", 5)
        box(c, x - 22, y - 34, 44, 34, "#FFF3DB")
    if n > 0:
        x, y = 7 * sin((n - 1) * 2.1), -n * 30 - 4
        poly(c, [(x - 105, y + 4), (x - 84, y - 22), (x + 84, y - 22), (x + 105, y + 4)], "#DB7078")
        poly(c, [(x - 22, y + 4), (x - 18, y - 22), (x + 18, y - 22), (x + 22, y + 4)], "#FFF9EC")
