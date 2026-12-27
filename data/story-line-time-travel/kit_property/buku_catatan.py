from engine.gambar import *

OPSI = dict(judul="YANG AKAN TERJADI", baris=["2015: ojek dari HP", "2016: video pendek", "2020: semua di rumah", "2022: AI bisa ngobrol"], jadi=1, coret=0)


def gambar(c, t, o):
    box(c, -262, -330, 540, 690, "#000000", 18, .16)
    box(c, -270, -340, 540, 690, "#3F5E8C", 18)
    box(c, -248, -326, 506, 662, "#FFF9EC", 10)
    for i in range(12):
        line(c, [(-236, -196 + i * 44), (244, -196 + i * 44)], "#BFD3E6", 3)
    line(c, [(-186, -326), (-186, 336)], "#F2A7A0", 3)
    for i in range(9):
        el(c, -262, -290 + i * 74, 14, 9, "#B9B6BC")
    text(c, str(o["judul"]), 32, -244, 36, "#D9432F")
    n = len(o["baris"])
    for i, s in enumerate(o["baris"]):
        u, s, y = cl(o["jadi"] * n - i), str(s), -200 + (i + 1) * 88 - 8
        if u > 0:
            text(c, s[:max(1, round(u * len(s)))], -170, y, 33, "#2B3450", rata="l")
        v = cl(o["coret"] * n - i)
        if v > 0:
            line(c, [(-174, y - 10), (-174 + v * (lebar_teks(c, s, 33) + 8), y - 14)], "#D9432F", 7)
