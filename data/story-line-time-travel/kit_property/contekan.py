from engine.gambar import *

OPSI = dict(centang=1, ai=0, lingkar=0, coret=0, halaman=0, dua=False, jari="")
BARIS = ("SANGU", "KOPI", "TIKTUK")


def _kertas(c, x, y, w, h):
    box(c, x, y, w, h, "#FFF9EC", 8)
    for i in range(1, int(h / 46)):
        line(c, [(x + 14, y + 20 + i * 46), (x + w - 14, y + 20 + i * 46)], "#C9DAE8", 3)


def _daftar(c, o):
    text(c, "CONTEKAN", 14, -262, 86, "#D9432F")
    for i, s in enumerate(BARIS):
        y = -142 + i * 104
        text(c, s, -140, y, 76, "#2B3450", rata="l")
        v = cl(o["centang"] * 3 - i)
        if v > 0:
            p = [(-236, y - 30), (-208, y - 2), (-164, y - 66)]
            line(c, p[:2] + [(lerp(p[1][0], p[2][0], v), lerp(p[1][1], p[2][1], v))], "#2E8453", 15)
    if o["ai"] > 0:
        a = cl(o["ai"])
        text(c, "AI YANG BISA", 8, 178, 62, "#2B3450", a=a)
        text(c, "NGOBROL", 8, 244, 62, "#2B3450", a=a)
        text(c, "NOV 2022, AMERIKA", 8, 304, 43, "#2B3450", a=a)
    if o["lingkar"] > 0:
        n = int(60 * cl(o["lingkar"])) + 2
        line(c, [(8 + 262 * cos(-2 + i * .108), 226 + (108 + i * .16) * sin(-2 + i * .108)) for i in range(n)], "#D9432F", 11)
    for i, (y, w) in enumerate(((158, 410), (224, 300), (290, 420))):
        v = cl(o["coret"] * 3 - i)
        if v > 0:
            line(c, [(8 - w / 2, y + 6), (8 - w / 2 + w * v, y - 8)], "#D9432F", 13)


def gambar(c, t, o):
    """The notebook as the script calls it: CONTEKAN. Origin: its centre; one page 580 x 780, `dua` an empty spread 1040 x 640."""
    if o["dua"]:
        box(c, -522, -318, 1058, 660, "#000000", 18, .16)
        box(c, -530, -326, 1060, 660, "#3F5E8C", 18)
        for q in (-1, 1):
            _kertas(c, -508 if q < 0 else 8, -306, 500, 620)
        poly(c, [(-34, -306), (34, -306), (34, 314), (-34, 314)], "#8A7A70", .16)
        for i in range(9):
            el(c, 0, -266 + i * 68, 16, 9, "#B9B6BC")
        if o["jari"]:
            for q in (-1, 1):  # thumbs on the lower corners
                line(c, [(q * 560, 330), (q * 452, 232)], o["jari"], 72)
        return
    box(c, -290, -376, 612, 790, "#000000", 18, .16)
    box(c, -300, -390, 600, 790, "#3F5E8C", 18)
    _kertas(c, -276, -372, 560, 756)
    n = int(o["halaman"])
    u = o["halaman"] - n
    if n == 0 and u == 0:
        _daftar(c, o)
    elif u > 0:  # a page going over, hinged on the left
        k = cos(pi * u)
        if k > 0:
            c.save()
            c.rectangle(-276, -420, 600, 840)
            c.clip()
            c.translate(-276, 0)
            c.transform(cr.Matrix(k, -.18 * sin(pi * u), 0, 1, 0, 0))
            c.translate(276, 0)
            _kertas(c, -276, -372, 560, 756)
            if n == 0:
                _daftar(c, o)
            box(c, -276, -372, 560, 756, "#8A7A70", 8, .22 * sin(pi * u))
            c.restore()
    for i in range(10):
        el(c, -290, -330 + i * 74, 15, 9, "#B9B6BC")
