from engine.gambar import *

KULIT, BAYANG = "#C98A5B", "#A96E43"
BIRU, GELAP = "#4F8FC0", "#3B729F"


def rambut(c, belakang):
    """A loose blue headscarf with a small brim, round cheeks, lines at the eyes: not Sari's, which is purple and tight."""
    if belakang:
        el(c, 0, 0, 112, 110, BIRU)
        poly(c, [(-108, 20), (108, 20), (140, 176), (-140, 176)], BIRU)
        return
    el(c, 0, -2, 114, 110, BIRU)
    poly(c, [(-112, 10), (112, 10), (142, 128), (96, 178), (0, 194), (-96, 178), (-142, 128)], BIRU)
    c.new_path()
    c.move_to(-96, 128)
    c.curve_to(-40, 164, 40, 164, 96, 128)
    garis(c, GELAP, 6, .7)
    el(c, 0, 12, 86, 82, GELAP)
    el(c, 0, 14, 82, 78, KULIT)
    c.new_path()  # brim
    c.move_to(-88, -22)
    c.curve_to(-62, -86, 62, -86, 88, -22)
    c.curve_to(56, -50, -56, -50, -88, -22)
    col(c, GELAP)
    c.fill()
    for q in (-1, 1):
        line(c, [(q * 24, 36), (q * 42, 38)], BAYANG, 4, .8)
        for y in (0, 10):
            line(c, [(q * 62, 8 + y), (q * 73, 4 + y)], BAYANG, 4, .8)


def celemek(c, belakang):
    """Brown dress, a cream apron with a wide pocket."""
    for i in range(6):
        for j in range(8):
            el(c, -120 + i * 48 + (j % 2) * 24, 30 + j * 36, 6, 6, "#E9B87A", .8)
    if belakang:
        return
    box(c, -62, 74, 124, 260, "#FFF3DB", 14)
    for q in (-1, 1):
        line(c, [(q * 52, 80), (q * 60, 0)], "#FFF3DB", 14)
    box(c, -44, 176, 88, 52, "#F0B429", 10)
    line(c, [(0, 178), (0, 226)], "#C98F2B", 4)


VARIAN = {
    "biasa": dict(kulit=KULIT, bayang=BAYANG, baju="#9A5A4A", baju2="#7F4739", celana="#5A3F33", w=98, T=215, kaki=150,
                  gaun=True, bulu_mata=True, rambut=rambut, motif=celemek),
}
SUARA = {"piper": dict(nada=1, tempo=.98), "gemini": dict(voice="Gacrux")}
