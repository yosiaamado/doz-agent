from engine.gambar import *

OPSI = dict(putaran=0, tahun="2025", nyala=0)


def gambar(c, t, o):
    if o["nyala"] > 0:
        glow(c, 0, 0, 340, "#6FE3FF", .7 * o["nyala"])
    for q in (-1, 1):
        poly(c, [(-62, q * 120), (62, q * 120), (48, q * 270), (-48, q * 270)], "#7A4B34")
        for i in range(3):
            el(c, 0, q * (170 + i * 32), 7, 7, "#5A3525")
    box(c, 138, -20, 30, 40, "#C98F2B", 8)
    el(c, 0, 0, 150, 150, "#F0B429")
    el(c, 0, 0, 128, 128, "#FFF9EC")
    for i in range(12):
        a = i * pi / 6
        line(c, [(104 * cos(a), 104 * sin(a)), ((92 if i % 3 else 84) * cos(a), (92 if i % 3 else 84) * sin(a))], TINTA, 5 if i % 3 else 9)
    box(c, -46, 28, 92, 40, "#23233A", 8)
    text(c, str(o["tahun"]), 0, 58, 30, "#6FE3FF")
    for panjang, tebal, laju, mula in ((56, 12, 1 / 12, -1.0), (84, 8, 1, .5)):
        a = mula + o["putaran"] * laju * 2 * pi
        line(c, [(0, 0), (panjang * sin(a), -panjang * cos(a))], "#D9432F" if laju == 1 else TINTA, tebal)
    el(c, 0, 0, 11, 11, TINTA)
