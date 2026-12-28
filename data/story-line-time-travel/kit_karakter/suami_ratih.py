from engine.gambar import *

KULIT = "#C98A5B"


def rambut(c, belakang):
    """Short, neat, parted on the side."""
    if belakang:
        el(c, 0, -6, 97, 92, "#2A1B1E")
        return
    el(c, 0, 0, 94, 90, KULIT)
    c.new_path()
    c.move_to(-95, 0)
    c.curve_to(-112, -92, -50, -122, 8, -116)
    c.curve_to(70, -120, 110, -84, 95, 0)
    c.curve_to(90, -32, 80, -48, 62, -58)
    c.curve_to(20, -66, -10, -74, -34, -84)
    c.curve_to(-50, -62, -84, -46, -95, 0)
    col(c, "#2A1B1E")
    c.fill()


def beruban(c, belakang):
    """2025: the same hair with grey at the temples and two laugh lines."""
    rambut(c, belakang)
    if not belakang:
        for q in (-1, 1):
            line(c, [(q * 92, -34), (q * 95, -6)], "#8D8488", 9)
            line(c, [(q * 27, 32), (q * 45, 35)], "#AC7146", 4, .8)


def kemeja(c, belakang):
    if belakang:
        return
    line(c, [(0, 20), (0, 240)], "#3F7F5C", 4)
    for q in (-1, 1):
        poly(c, [(0, 20), (q * 44, 0), (q * 38, 40)], "#7CC79B")
    for i in range(4):
        el(c, 0, 62 + i * 42, 5, 5, "#FFF9EC")


_D = dict(kulit=KULIT, bayang="#AC7146", baju="#57A96C", baju2="#458C58", celana="#3B3F52", w=86, T=215, kaki=195,
          dewasa=True, rambut=rambut, motif=kemeja)
VARIAN = {"biasa": _D, "tua": dict(_D, rambut=beruban)}
SUARA = {"piper": dict(nada=-2, tempo=1.0), "gemini": dict(voice="Iapetus")}
