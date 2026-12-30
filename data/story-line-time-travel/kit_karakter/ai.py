from engine.gambar import *


def rambut(c, belakang):
    """A round screen for a head: antenna, earphones, no hair."""
    line(c, [(0, -88), (0, -128)], "#3B2747", 9)
    el(c, 0, -138, 17, 17, "#FFD84D")
    if belakang:
        el(c, 0, 0, 100, 94, "#F2F6FA")
        return
    el(c, 0, 0, 102, 96, "#F2F6FA")
    el(c, 0, 4, 84, 76, "#6FD6E8")
    for q in (-1, 1):
        box(c, q * 104 - 17, -32, 34, 66, "#E8547C", 15)


def baju(c, belakang):
    if not belakang:
        box(c, -34, 70, 68, 58, "#FFF9EC", 22)
        poly(c, [(-16, 122), (6, 124), (-20, 144)], "#FFF9EC")
        for i in (-1, 0, 1):
            el(c, i * 17, 98, 6, 6, "#E8547C")


VARIAN = {"biasa": dict(kulit="#6FD6E8", bayang="#4FB4C8", baju="#7D5A9B", baju2="#66477F", celana="#4B3563",
                        T=190, w=74, kaki=150, rambut=rambut, motif=baju)}
SUARA = {"piper": dict(nada=6, tempo=1.1), "gemini": dict(voice="Leda")}
