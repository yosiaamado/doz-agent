from engine.gambar import *

OPSI = dict(jari="", lengan="")


def gambar(c, t, o):
    """An open cardboard box with what was on a desk. Origin: the middle of its front; 360 x 220."""
    box(c, -150, -168, 300, 90, "#8A5F3A", 4)  # inside of the back
    for i in range(4):  # plant
        a = -1.9 + i * .32
        line(c, [(-96, -120), (-96 + 78 * cos(a - .1), -122 + 84 * sin(a))], "#3E8E57", 17)
    box(c, -122, -136, 52, 60, "#D9636B", 6)
    box(c, -34, -204, 86, 130, "#8E5836", 5)  # picture frame
    box(c, -25, -195, 68, 112, "#CDE3EE", 3)
    el(c, 9, -140, 17, 18, "#D99A68")
    box(c, -10, -121, 38, 40, "#D9636B", 10)
    box(c, 74, -138, 54, 70, "#4E8FB8", 8)  # mug
    c.new_path()
    c.arc(132, -108, 16, -pi / 2, pi / 2)
    garis(c, "#4E8FB8", 9)
    poly(c, [(-180, -104), (-150, -168), (-132, -168), (-150, -104)], "#D9B27C")
    poly(c, [(180, -104), (150, -168), (132, -168), (150, -104)], "#C99E64")
    box(c, -180, -106, 360, 220, "#C99E64", 6)
    box(c, 96, -106, 84, 220, "#A97F48", 6, .4)
    box(c, -180, -106, 360, 14, "#D9B27C", 4)
    box(c, -26, -106, 52, 220, "#E3C79A", 0, .75)
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 196, -8 + i * 29), (q * (146 - (i % 3 == 1) * 9), -12 + i * 29)], o["jari"], 28)
