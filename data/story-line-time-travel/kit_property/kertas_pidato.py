from engine.gambar import *

OPSI = dict(lipat=0, jari="", judul="PIDATO")


def gambar(c, t, o):
    """Dito's speech, written by hand. Origin: its middle; 300 x 380 open. `lipat` 0 to 1 folds the lower half up."""
    u = o["lipat"]
    h = 190
    if u < .5:
        k = cos(pi * u)
        box(c, -146, 6, 304, h * k + 4, "#000000", 4, .14)
        box(c, -150, 0, 300, h * k, "#FFF9EC")
        for i in range(4):
            y = (24 + i * 40) * k
            line(c, [(-116, y), (-116 + (232, 210, 226, 120)[i], y)], "#5B6E9E", 6)
    box(c, -146, -h + 8, 304, h, "#000000", 4, .14)
    box(c, -150, -h, 300, h, "#FFF9EC", 3)
    if u < .98:
        text(c, str(o["judul"]), 0, -132, 50, "#2B3450")
        line(c, [(-74, -116), (76, -120)], "#D9432F", 6)
        for i in range(3):
            line(c, [(-116, -80 + i * 34), (-116 + (228, 190, 220)[i], -80 + i * 34)], "#5B6E9E", 6)
    if u >= .5:
        k = -cos(pi * u)
        box(c, -150, -h * k, 300, h * k, "#E9DFC8", 3)
    line(c, [(-150, 0), (150, 0)], "#D8CDB8", 4)
    if o["jari"]:
        y0 = -40 if u > .5 else 40
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 172, y0 + i * 25), (q * 132, y0 - 4 + i * 25)], o["jari"], 24)
