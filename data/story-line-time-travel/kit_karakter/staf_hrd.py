from engine.gambar import *

KULIT, RAMBUT = "#E3B38A", "#6A4A3E"


def rambut(c, belakang):
    if belakang:
        el(c, 0, -4, 98, 94, RAMBUT)
        return
    el(c, 0, 0, 94, 90, KULIT)
    c.new_path()
    c.move_to(-96, 34)
    c.curve_to(-118, -86, -60, -116, 0, -112)
    c.curve_to(66, -116, 118, -86, 96, 34)
    c.curve_to(94, -16, 84, -44, 60, -62)
    c.curve_to(10, -52, -44, -56, -70, -34)
    c.curve_to(-86, -16, -92, 8, -96, 34)
    col(c, RAMBUT)
    c.fill()
    for q in (-1, 1):  # reading glasses low on the nose, on a chain
        rr(c, q * 36 - 27, 14, 54, 30, 13)
        c.set_line_width(5)
        col(c, "#4A5C8C")
        c.stroke()
        line(c, [(q * 63, 24), (q * 92, 14)], "#4A5C8C", 5)
        line(c, [(q * 92, 14), (q * 98, 70)], "#F0B429", 3)
    line(c, [(-9, 25), (9, 25)], "#4A5C8C", 5)


def cepol(c):
    el(c, 0, -112, 40, 32, RAMBUT)


def setelan(c, belakang):
    if belakang:
        return
    poly(c, [(-36, 0), (36, 0), (0, 120)], "#FFFFFF")
    for q in (-1, 1):
        poly(c, [(q * 34, 0), (q * 58, 8), (q * 50, 60), (0, 128)], "#E9D3A8")
    line(c, [(0, 130), (0, 240)], "#B39A6B", 4)
    box(c, 34, 100, 46, 26, "#FFFFFF", 4)
    box(c, 40, 110, 34, 5, "#8A93A5", 2)


VARIAN = {
    "biasa": dict(kulit=KULIT, bayang="#C48F66", baju="#D9BE8C", baju2="#C2A671", celana="#5A4B3A", w=78, T=212, kaki=185,
                  dewasa=True, bulu_mata=True, rambut=rambut, sanggul=cepol, motif=setelan),
}
SUARA = {"piper": dict(nada=2.5, tempo=.98), "gemini": dict(voice="Erinome")}
