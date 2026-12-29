from engine.gambar import *

KULIT, BAYANG = "#B87B4E", "#985F38"


def rambut(c, belakang):
    """Navy cap, short grey-black hair, thick glasses-free face with a full moustache."""
    if belakang:
        el(c, 0, -4, 97, 93, TINTA)
        box(c, -98, -96, 196, 66, "#24406B", 40)
        return
    el(c, 0, 0, 94, 90, KULIT)
    for q in (-1, 1):
        el(c, q * 90, -14, 12, 26, "#4A4145")
    c.new_path()
    c.move_to(-96, -34)
    c.curve_to(-104, -132, 104, -132, 96, -34)
    c.close_path()
    col(c, "#2F5388")
    c.fill()
    el(c, 0, -38, 108, 17, "#24406B")
    box(c, -34, -100, 68, 40, "#FFD84D", 8)
    text(c, "LIFT", 0, -70, 28, "#24406B")
    c.new_path()
    c.move_to(-40, 36)
    c.curve_to(-24, 16, 24, 16, 40, 36)
    c.curve_to(20, 30, -20, 30, -40, 36)
    col(c, "#4A4145")
    c.fill()


def baju(c, belakang):
    if belakang:
        return
    line(c, [(0, 18), (0, 250)], "#24406B", 6)
    for q in (-1, 1):
        poly(c, [(0, 20), (q * 44, 0), (q * 38, 40)], "#24406B")
        box(c, q * 48 - 28, 74, 56, 46, "#24406B", 6)
    box(c, -140, 214, 280, 24, "#FFD84D")
    box(c, 34, 60, 26, 26, "#C3CAD6", 4)


VARIAN = {"biasa": dict(kulit=KULIT, bayang=BAYANG, baju="#4A78B5", baju2="#3A6299", celana="#3A6299", T=206, w=90, kaki=190,
                        dewasa=True, rambut=rambut, motif=baju)}
SUARA = {"piper": dict(nada=-2, tempo=.98), "gemini": dict(voice="Charon")}
