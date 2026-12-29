from engine.gambar import *

OPSI = dict(judul="YANG AKAN TERJADI", baris=["2015: ojek dari HP", "2016: video pendek", "2020: semua di rumah", "2022: AI bisa ngobrol"], jadi=1, coret=0,
            ukuran=33, jarak=88, centang=0, lingkar=0, lingkar_ke=-1, pudar=[], sampul="", rebah=1, terbuka=False, jari="")


def _sampul(c, s):
    """Closed: the same blue cover, a red sticker with the warning."""
    box(c, -262, -330, 540, 690, "#000000", 18, .16)
    box(c, -252, -330, 530, 680, "#FFF9EC", 12)
    box(c, -270, -340, 540, 690, "#3F5E8C", 18)
    box(c, -270, -340, 66, 690, "#2E4669", 18)
    for i in range(9):
        el(c, -262, -290 + i * 74, 14, 9, "#B9B6BC")
    c.save()
    c.translate(32, -20)
    c.rotate(-.05)
    box(c, -200, -128, 400, 256, "#FFF9EC", 16)
    box(c, -188, -116, 376, 232, "#D9432F", 12)
    b = s.split("\n")
    for i, k in enumerate(b):
        uk = min(92, 92 * 336 / lebar_teks(c, k, 92))
        text(c, k, 0, 30 + (i - (len(b) - 1) / 2) * 98, uk, "#FFF9EC")
    c.restore()


def _terbuka(c, o):
    """Open in someone's hands, seen by whoever sits opposite: the outside of both covers, the warning on the front one."""
    poly(c, [(-520, -318), (0, -276), (520, -318), (520, 330), (0, 372), (-520, 330)], "#FFF9EC")
    for s, w in ((-1, "#375380"), (1, "#3F5E8C")):
        poly(c, [(0, -262), (s * 534, -306), (s * 534, 352), (0, 392)], w)
    box(c, -30, -266, 60, 660, "#2E4669", 10)
    for i in range(9):
        el(c, 0, -226 + i * 72, 15, 9, "#B9B6BC")
    c.save()
    c.translate(284, 34)
    c.rotate(-.08)
    box(c, -190, -122, 380, 244, "#FFF9EC", 16)
    box(c, -178, -110, 356, 220, "#D9432F", 12)
    b = str(o["sampul"]).split("\n")
    for i, k in enumerate(b):
        text(c, k, 0, 28 + (i - (len(b) - 1) / 2) * 92, min(86, 86 * 316 / lebar_teks(c, k, 86)), "#FFF9EC")
    c.restore()
    if o["jari"]:  # the reader's fingers on the outside
        for s in (-1, 1):
            for i in range(4):
                line(c, [(s * 548, 120 + i * 44), (s * (452 - (i % 3 == 1) * 14), 112 + i * 44)], o["jari"], 40)


def gambar(c, t, o):
    c.scale(1, o["rebah"])
    if o["terbuka"]:
        return _terbuka(c, o)
    if o["sampul"]:
        return _sampul(c, str(o["sampul"]))
    box(c, -262, -330, 540, 690, "#000000", 18, .16)
    box(c, -270, -340, 540, 690, "#3F5E8C", 18)
    box(c, -248, -326, 506, 662, "#FFF9EC", 10)
    for i in range(12):
        line(c, [(-236, -196 + i * 44), (244, -196 + i * 44)], "#BFD3E6", 3)
    line(c, [(-186, -326), (-186, 336)], "#F2A7A0", 3)
    for i in range(9):
        el(c, -262, -290 + i * 74, 14, 9, "#B9B6BC")
    text(c, str(o["judul"]), 32, -244, 36, "#D9432F")
    n, uk = len(o["baris"]), o["ukuran"]
    for i, s in enumerate(o["baris"]):
        u, s, y = cl(o["jadi"] * n - i), str(s), -200 + (i + 1) * o["jarak"] - 8
        if u > 0:
            text(c, s[:max(1, round(u * len(s)))], -170, y, uk, "#2B3450", rata="l", a=o["pudar"][i] if i < len(o["pudar"]) else 1)
        v = cl(o["coret"] * n - i)
        if v > 0:
            line(c, [(-174, y - 10), (-174 + v * (lebar_teks(c, s, uk) + 8), y - 14)], "#D9432F", 7)
        v = cl(o["centang"] * n - i)
        if v > 0:  # a tick in the margin
            p = [(-236, y - uk * .4), (-220, y - 4), (-190, y - uk)]
            line(c, [p[0], (lerp(p[0][0], p[1][0], min(1, v * 2)), lerp(p[0][1], p[1][1], min(1, v * 2)))], "#2E8453", 12)
            if v > .5:
                line(c, [p[1], (lerp(p[1][0], p[2][0], v * 2 - 1), lerp(p[1][1], p[2][1], v * 2 - 1))], "#2E8453", 12)
    if o["lingkar"] > 0 and n:  # a red ring round one line, the last by default
        w, y = lebar_teks(c, str(o["baris"][o["lingkar_ke"]]), uk), -200 + (o["lingkar_ke"] % n + 1) * o["jarak"] - 8 - uk * .34
        c.save()
        c.translate(-170 + w / 2, y)
        c.rotate(-.04)
        c.scale(w / 2 + 30, uk * .95)
        c.new_path()
        c.arc(0, 0, 1, -2.4, -2.4 + 2 * pi * 1.04 * cl(o["lingkar"]))
        c.restore()
        garis(c, "#D9432F", 7)
