from engine.gambar import *

KULIT = "#CF9A6A"
PUTIH, ABU = "#F1EEEA", "#CFC8C6"


def sanggul(c):
    el(c, 0, -122, 54, 40, ABU)
    el(c, 0, -120, 42, 28, PUTIH)
    line(c, [(-62, -138), (52, -106)], "#8E5836", 9)
    el(c, -64, -139, 9, 9, "#F0B94F")


def rambut(c, belakang):
    if belakang:
        el(c, 0, -4, 98, 95, PUTIH)
        el(c, 0, -52, 52, 42, ABU)
        el(c, 0, -54, 40, 31, PUTIH)
        return
    c.new_path()
    c.move_to(-97, 16)
    c.curve_to(-112, -84, -54, -108, 0, -107)
    c.curve_to(54, -108, 112, -84, 97, 16)
    c.curve_to(90, -30, 52, -56, 0, -72)
    c.curve_to(-52, -56, -90, -30, -97, 16)
    col(c, PUTIH)
    c.fill()
    for q in (-1, 1):
        c.new_path()
        c.move_to(q * 12, -86)
        c.curve_to(q * 52, -76, q * 80, -50, q * 90, -14)
        garis(c, ABU, 5)
        for y in (0, 11):  # laugh lines
            line(c, [(q * 63, 3 + y), (q * 77, -2 + y * 1.4)], "#A97148", 4, .8)
        c.new_path()
        c.move_to(q * 26, 28)
        c.curve_to(q * 40, 36, q * 42, 48, q * 36, 58)
        garis(c, "#A97148", 4, )
        el(c, q * 91, 34, 7, 9, "#F0B94F")


def kebaya(c, belakang):
    """Floral kebaya, a brown batik cloth to the ankles, and her cooking apron in front."""
    for j in range(7):
        for i in range(-3, 4):
            x, y = i * 44 + (j % 2) * 22, 22 + j * 34
            for a in range(5):
                el(c, x + 9 * cos(a * 2 * pi / 5 - pi / 2), y + 9 * sin(a * 2 * pi / 5 - pi / 2), 6.5, 6.5, "#F7D9C4")
            el(c, x, y, 5, 5, "#F0B94F")
    box(c, -160, 214, 320, 200, "#7A4B34")
    for i in range(-3, 4):
        for j in range(4):
            x, y = i * 34 + (j % 2) * 17, 232 + j * 27
            poly(c, [(x, y - 11), (x + 11, y), (x, y + 11), (x - 11, y)], "#D9A866")
            el(c, x, y, 4, 4, "#7A4B34")
    if belakang:
        for q in (-1, 1):
            line(c, [(q * 70, 0), (0, 150), (q * 10, 210)], "#FFF3DB", 12)
        return
    poly(c, [(-26, 0), (26, 0), (0, 58)], KULIT)
    for q in (-1, 1):
        line(c, [(q * 28, -2), (0, 62)], "#FFF3DB", 8)
        line(c, [(q * 58, -6), (q * 46, 104)], "#E6D9B8", 12)
    box(c, -58, 96, 116, 178, "#FFF3DB", 18)
    box(c, -100, 146, 200, 13, "#E6D9B8")
    box(c, -36, 176, 72, 52, "#EFE0BD", 9)
    line(c, [(-36, 182), (36, 182)], "#C4515A", 6)


VARIAN = {"warung": dict(kulit=KULIT, bayang="#B07D50", baju="#3E8C86", baju2="#2F7570", celana="#7A4B34", w=78, T=298, kaki=36,
                         dewasa=False, gaun=True, bulu_mata=True, rambut=rambut, sanggul=sanggul, motif=kebaya)}
SUARA = {"piper": dict(nada=1, tempo=.92), "gemini": dict(voice="Gacrux")}
