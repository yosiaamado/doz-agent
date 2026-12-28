from engine.gambar import *

KULIT, BAYANG, COKLAT = "#D99A68", "#BC7D4E", "#3E2723"


def rambut(c, belakang):
    if belakang:
        el(c, 0, -4, 97, 94, COKLAT)
        return
    c.new_path()
    c.move_to(-96, 14)
    c.curve_to(-116, -84, -56, -118, 0, -114)
    c.curve_to(56, -118, 116, -84, 96, 14)
    c.curve_to(92, -20, 84, -34, 74, -42)
    c.curve_to(30, -30, -30, -30, -74, -42)
    c.curve_to(-84, -34, -92, -20, -96, 14)
    col(c, COKLAT)
    c.fill()


def kuncir_dua(c):
    """Two high bunches with red bands, the band her mother wears."""
    for q in (-1, 1):
        el(c, q * 112, -52, 44, 50, COKLAT)
        el(c, q * 128, -14, 26, 38, COKLAT)
        el(c, q * 84, -64, 15, 19, "#D9432F")


def kaus(c, belakang):
    if not belakang:
        bintang(c, 0, 82, 34, "#FFF3DB")


def seragam(c, belakang):
    """First year of primary school: white shirt, red tie, backpack straps."""
    if belakang:
        box(c, -48, 14, 96, 110, "#4E8FB8", 20)
        return
    for q in (-1, 1):
        poly(c, [(0, 16), (q * 30, 0), (q * 26, 28)], "#E4EDF5")
        line(c, [(q * 44, 0), (q * 46, 104)], "#4E8FB8", 15)
    poly(c, [(-9, 16), (9, 16), (15, 66), (0, 80), (-15, 66)], "#D9432F")
    box(c, -90, 112, 180, 60, "#D9432F")


VARIAN = {
    "biasa": dict(kulit=KULIT, bayang=BAYANG, baju="#F0B429", baju2="#D0951C", celana="#4E8FB8", w=60, T=140, kaki=90,
                  bulu_mata=True, rambut=rambut, sanggul=kuncir_dua, motif=kaus),
    "sekolah": dict(kulit=KULIT, bayang=BAYANG, baju="#FFFFFF", baju2="#DDE4EA", celana="#D9432F", w=60, T=140, kaki=90,
                    bulu_mata=True, rambut=rambut, sanggul=kuncir_dua, motif=seragam),
}
SUARA = {"piper": dict(nada=7, tempo=1.05), "gemini": dict(voice="Leda")}
