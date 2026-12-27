from engine.gambar import *

OPSI = {}


def gambar(c, t, o):
    box(c, -52, -92, 104, 184, "#23233A", 20)
    box(c, -43, -78, 86, 156, "#7FD0F0", 8)
    warna = ("#F07A3C", "#3FA66B", "#FFF9EC", "#D9432F", "#F0B429")
    for i in range(3):
        for j in range(4):
            box(c, -34 + i * 25, -64 + j * 30, 19, 19, warna[(i * 2 + j) % 5], 5)
