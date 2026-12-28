from engine.gambar import *

OPSI = dict(bentuk="roda", nama="", warna="#E8743B", warna2="#FFF9EC", kartu=True)
BENTUK = ("roda", "tas", "pesawat", "putar", "chat", "otak", "dompet", "makan", "kopi")


def _tanda(c, b, w, k):
    if b == "roda":
        for r, h in ((62, w), (42, k), (14, w)):
            el(c, 0, 0, r, r, h)
        for i in range(3):
            a = i * pi / 3
            line(c, [(-50 * cos(a), -50 * sin(a)), (50 * cos(a), 50 * sin(a))], w, 8)
    elif b == "tas":
        c.new_path()
        c.arc(0, -28, 26, pi, 2 * pi)
        garis(c, w, 11)
        poly(c, [(-52, -28), (52, -28), (62, 58), (-62, 58)], w)
        c.new_path()
        c.arc(0, 2, 24, .2, pi - .2)
        garis(c, k, 9)
    elif b == "pesawat":
        poly(c, [(-64, 0), (66, -56), (26, 58), (0, 18)], w)
        poly(c, [(0, 18), (66, -56), (-8, 48)], k, .55)
    elif b == "putar":
        poly(c, [(-34, -58), (62, 0), (-34, 58)], w)
        box(c, -64, -58, 16, 116, w, 8)
    elif b == "chat":
        box(c, -62, -50, 124, 86, w, 34)
        poly(c, [(-34, 24), (4, 30), (-40, 62)], w)
        for i in (-1, 0, 1):
            el(c, i * 28, -7, 9, 9, k)
    elif b == "otak":
        for i in range(8):
            a = i * pi / 4
            line(c, [(0, 0), (48 * cos(a), 48 * sin(a))], w, 8)
            el(c, 50 * cos(a), 50 * sin(a), 13, 13, w)
        el(c, 0, 0, 25, 25, w)
        el(c, 0, 0, 11, 11, k)
    elif b == "dompet":
        box(c, -62, -42, 124, 90, w, 16)
        box(c, 16, -12, 56, 32, k, 12)
        el(c, 34, 4, 8, 8, w)
    elif b == "makan":
        c.new_path()
        c.arc(0, 0, 60, 0, pi)
        c.close_path()
        col(c, w)
        c.fill()
        box(c, -24, 56, 48, 10, w, 5)
        for i in (-1, 0, 1):
            line(c, [(i * 26, -14), (i * 26 + 8, -32), (i * 26 - 4, -52)], w, 8)
    elif b == "kopi":  # paper cup to go
        poly(c, [(-44, -30), (44, -30), (32, 64), (-32, 64)], w)
        box(c, -52, -48, 104, 20, w, 8)
        box(c, -38, -62, 76, 18, w, 7)
        poly(c, [(-40, 2), (40, 2), (36, 34), (-36, 34)], k)
    else:
        raise ValueError(f"unknown bentuk {b!r}; use {', '.join(BENTUK)}")


def gambar(c, t, o):
    if o["kartu"]:
        box(c, -100, -92, 200, 200, "#000000", 48, .14)
        box(c, -100, -100, 200, 200, o["warna"], 48)
        _tanda(c, o["bentuk"], o["warna2"], o["warna"])
    else:
        _tanda(c, o["bentuk"], o["warna"], o["warna2"])
    if o["nama"]:
        isi, tepi = o["warna"], "#FFF9EC"
        if sum(hx(isi)[:3]) > 2.2:  # a light icon needs a dark name
            isi = o["warna2"] if sum(hx(o["warna2"])[:3]) < 2.2 else "#3A2748"
        w = text(c, str(o["nama"]), 0, 174, 62, isi, tepi=tepi, tebal_tepi=14)
        o["_catat"]("nama logo", -w / 2, 124, w / 2, 186)
