from engine.gambar import *

KULIT, BAYANG, JEPIT = "#C88A5C", "#A66C42", "#F6C945"


def rambut(c, belakang):
    """Chin-length bob with a straight fringe, yellow clip, round gold earrings, a mole under one eye:
    the same four things in every year, so she is recognised."""
    if belakang:
        box(c, -112, -104, 224, 190, TINTA, 88)
        return
    el(c, 0, 0, 94, 90, KULIT)  # `dewasa` gives long trousers but also a beard shadow
    c.new_path()
    c.move_to(-108, 74)
    c.curve_to(-128, -50, -96, -118, 0, -118)
    c.curve_to(96, -118, 128, -50, 108, 74)
    c.curve_to(98, 84, 80, 82, 72, 72)
    c.curve_to(90, 30, 88, -8, 80, -36)
    c.line_to(-80, -36)
    c.curve_to(-88, -8, -90, 30, -72, 72)
    c.curve_to(-80, 82, -98, 84, -108, 74)
    c.close_path()
    col(c, TINTA)
    c.fill()
    for x in (-40, 0, 40):
        line(c, [(x, -58), (x + 2, -42)], "#4A343A", 4)
    line(c, [(48, -76), (92, -52)], JEPIT, 14)
    el(c, 52, 29, 5, 5, "#5A2F1E")
    for q in (-1, 1):
        el(c, q * 84, 62, 13, 13, "#F0B429")
        el(c, q * 84, 62, 6, 6, TINTA)


def rambut_belakang(c):
    box(c, -110, -60, 220, 146, "#1E1316", 60)


def blazer(c, belakang):
    if belakang:
        return
    poly(c, [(-34, 0), (34, 0), (0, 130)], "#FFF9EC")
    for q in (-1, 1):
        poly(c, [(q * 34, 0), (q * 56, 8), (q * 50, 60), (0, 138)], "#2E8077")


def polo(c, belakang):
    if belakang:
        return
    for q in (-1, 1):
        poly(c, [(q * 6, 6), (q * 40, 0), (q * 34, 40)], "#FFF9EC")
    line(c, [(0, 20), (0, 80)], "#C9552F", 5)
    box(c, -8, 46, 62, 30, "#FFF9EC", 5)
    text(c, "LARAS", 23, 67, 17.5, "#2B3450")


def barista(c, belakang):
    """Brown apron over a cream shirt, the name tag on its bib."""
    if belakang:
        line(c, [(-46, 0), (40, 200)], "#8A4B2E", 13)
        line(c, [(46, 0), (-40, 200)], "#8A4B2E", 13)
        return
    for q in (-1, 1):
        poly(c, [(q * 6, 6), (q * 40, 0), (q * 32, 34)], "#FFFFFF")
        line(c, [(q * 48, 0), (q * 42, 60)], "#74401F", 13)
    box(c, -54, 52, 108, 90, "#8A4B2E", 10)
    box(c, -74, 128, 148, 110, "#8A4B2E", 8)
    box(c, -44, 152, 88, 44, "#74401F", 8)
    box(c, -36, 66, 72, 32, "#FFF9EC", 5)
    text(c, "LARAS", 0, 89, 20, "#2B3450")


def rantang(c, belakang):
    """2024: her own business. A green apron with a small rantang on the bib over a cream shirt."""
    if belakang:
        line(c, [(-46, 0), (40, 200)], "#2F8078", 13)
        line(c, [(46, 0), (-40, 200)], "#2F8078", 13)
        return
    for q in (-1, 1):
        poly(c, [(q * 6, 6), (q * 40, 0), (q * 32, 34)], "#FFFFFF")
        line(c, [(q * 48, 0), (q * 42, 60)], "#23655F", 13)
    box(c, -56, 50, 112, 92, "#2F8078", 10)
    box(c, -76, 128, 152, 110, "#2F8078", 8)
    for i in range(3):
        box(c, -22, 114 - i * 17, 44, 14, "#FFF3DB", 4)
    c.new_path()
    c.arc(0, 84, 28, pi, 2 * pi)
    garis(c, "#F6C945", 6)
    text(c, "RANTANG", 0, 172, 27, "#FFF3DB")


_D = dict(kulit=KULIT, bayang=BAYANG, w=76, T=205, kaki=185, dewasa=True, bulu_mata=True, rambut=rambut, sanggul=rambut_belakang)
VARIAN = {
    "pendiri": dict(_D, baju="#23655F", baju2="#1C534E", celana="#23303A", motif=blazer),
    "kasir": dict(_D, baju="#E8743B", baju2="#CB5F2B", celana="#3E5077", motif=polo),
    "barista": dict(_D, baju="#F6E7C8", baju2="#DCC69B", celana="#3B3F52", motif=barista),
    "rantang": dict(_D, baju="#F6E7C8", baju2="#DCC69B", celana="#3B3F52", motif=rantang),
}
SUARA = {"piper": dict(nada=4, tempo=1.0), "gemini": dict(voice="Kore")}
