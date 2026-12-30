from engine.gambar import *

MUKA = "#FFC94D"


def rambut(c, belakang):
    """A round talking face like a speech bubble, an East Javanese head cloth, a small moustache."""
    if belakang:
        el(c, 0, 0, 100, 96, "#FFF9EC")
        return
    poly(c, [(-86, 48), (-46, 84), (-104, 112)], "#FFF9EC")
    el(c, 0, 0, 104, 99, "#FFF9EC")
    el(c, 0, 3, 90, 85, MUKA)
    c.save()  # the head cloth: a dark band rising to a soft point
    c.new_path()
    c.move_to(-103, -22)
    c.curve_to(-100, -92, -58, -112, -26, -112)
    c.curve_to(-4, -112, 6, -150, 34, -146)
    c.curve_to(42, -126, 34, -114, 44, -106)
    c.curve_to(82, -94, 102, -64, 103, -22)
    c.curve_to(60, -58, 30, -48, 0, -34)
    c.curve_to(-30, -48, -60, -58, -103, -22)
    c.close_path()
    col(c, "#7A2E1E")
    c.fill_preserve()
    c.clip()
    for i in range(-3, 4):
        for j in range(4):
            x, y = i * 34 + (j % 2) * 17, -128 + j * 27
            poly(c, [(x, y - 7), (x + 7, y), (x, y + 7), (x - 7, y)], "#E0A24E")
    c.restore()
    for q in (-1, 1):
        c.new_path()
        c.move_to(0, 24)
        c.curve_to(q * 10, 17, q * 24, 20, q * 38, 31)
        c.curve_to(q * 24, 36, q * 10, 36, 0, 30)
        c.close_path()
        col(c, "#4A2C22")
        c.fill()


def baju(c, belakang):
    """A striped lurik jacket over a white shirt."""
    for i in range(-4, 5):
        box(c, i * 24 - 4, 0, 8, 260, "#1F5953")
    if not belakang:
        poly(c, [(-32, 0), (32, 0), (16, 260), (-16, 260)], "#FFF9EC")


VARIAN = {"biasa": dict(kulit=MUKA, bayang="#E0A535", baju="#2F7F77", baju2="#276D66", celana="#33364C",
                        T=190, w=74, kaki=150, rambut=rambut, motif=baju)}
SUARA = {"piper": dict(nada=-1, tempo=1.0), "gemini": dict(voice="Umbriel")}
