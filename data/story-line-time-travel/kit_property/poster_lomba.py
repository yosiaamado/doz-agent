from engine.gambar import *

OPSI = dict(jenis="poster", lingkar=0)


def _poster(c):
    box(c, -330, -460, 660, 920, "#000000", 10, .2)
    box(c, -340, -470, 680, 940, "#FFF9EC", 10)
    box(c, -314, -444, 628, 888, "#2F6FB5", 6)
    for i in range(12):
        a = i * pi / 6
        poly(c, [(0, 60), (330 * cos(a), 60 + 330 * sin(a)), (330 * cos(a + .24), 60 + 330 * sin(a + .24))], "#FFFFFF", .1)
    text(c, "LOMBA AI", 0, -304, 116, "#FFD84D")
    text(c, "ANTAR SMK", 0, -200, 88, "#FFF9EC")
    el(c, 0, 40, 128, 128, "#FFD84D")  # a bulb with a smile
    box(c, -52, 150, 104, 66, "#C9CFD6", 12)
    for y in (172, 194):
        line(c, [(-46, y), (46, y)], "#8A93A5", 6)
    for q in (-1, 1):
        el(c, q * 40, 24, 12, 17, TINTA)
    c.new_path()
    c.arc(0, 44, 42, .35, pi - .35)
    garis(c, TINTA, 9)
    box(c, -314, 300, 628, 144, "#E8743B")
    text(c, "GOTONG", 0, 402, 96, "#FFF9EC")


def _juara(c, o):
    box(c, -390, -550, 800, 1130, "#000000", 10, .22)
    box(c, -400, -560, 800, 1120, "#FFF9EC", 10)
    for d, w in ((28, 12), (50, 4)):
        rr(c, -400 + d, -560 + d, 800 - 2 * d, 1120 - 2 * d, 8)
        garis(c, "#D69E38", w)
    text(c, "JUARA 1", 0, -350, 148, "#D9432F")
    box(c, -300, -292, 600, 160, "#2F7F77", 16)
    text(c, "CAK GPT", 0, -168, 128, "#FFD84D")
    text(c, "PEMBUAT", 0, -32, 58, "#8A7A5A")
    text(c, "WULAN", 0, 88, 124, "#24304F")
    text(c, "GURU", 0, 180, 58, "#8A7A5A")
    text(c, "DITO", 0, 336, 132, "#24304F")
    u = o["lingkar"]
    if u > 0:
        c.save()
        c.translate(0, 292)
        c.scale(1, .37)
        c.new_path()
        c.arc(0, 0, 252, -2.2, -2.2 + 2 * pi * 1.04 * min(1, u))
        c.restore()
        garis(c, "#D9432F", 17)
    for q in (-1, 1):
        el(c, q * 280, 440, 38, 38, "#F0B94F")
        el(c, q * 280, 440, 25, 25, "#D69E38")


def gambar(c, t, o):
    """`poster`: GoTong's contest, 680 x 940. `juara`: the winner's sheet, 800 x 1120, `lingkar` 0 to 1 draws a red ring round DITO. Origin: the centre."""
    _juara(c, o) if o["jenis"] == "juara" else _poster(c)
