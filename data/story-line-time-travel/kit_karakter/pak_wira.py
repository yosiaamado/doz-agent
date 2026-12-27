from engine.gambar import *

PERAK = "#B9B6BC"


def rambut(c, belakang):
    if belakang:
        el(c, 0, -4, 97, 93, PERAK)
        return
    c.new_path()
    c.move_to(-95, 6)
    c.curve_to(-112, -90, -50, -116, 6, -112)
    c.curve_to(64, -116, 110, -82, 95, 6)
    c.curve_to(88, -34, 74, -60, 40, -66)
    c.curve_to(0, -72, -40, -68, -66, -52)
    c.curve_to(-84, -40, -90, -20, -95, 6)
    col(c, PERAK)
    c.fill()
    line(c, [(-52, -84), (0, -96), (54, -84)], "#97939C", 5, .8)
    for q in (-1, 1):
        line(c, [(q * 3, 33), (q * 25, 36)], "#77737E", 11)  # moustache


def jas(c, belakang):
    if belakang:
        return
    poly(c, [(-44, 0), (44, 0), (0, 150)], "#FFFFFF")
    poly(c, [(-11, 16), (11, 16), (15, 116), (0, 138), (-15, 116)], "#A8323E")
    for q in (-1, 1):
        poly(c, [(q * 38, 0), (q * 66, 10), (q * 54, 66), (0, 154)], "#6B7284")
    line(c, [(0, 154), (0, 250)], "#3C4150", 4)


VARIAN = {
    "jas": dict(kulit="#D8A47C", bayang="#BA8560", baju="#565D70", baju2="#474D5E", celana="#474D5E",
                T=225, w=98, kaki=195, dewasa=True, rambut=rambut, motif=jas),
}
SUARA = {"piper": dict(nada=-3, tempo=.92), "gemini": dict(voice="Charon")}
