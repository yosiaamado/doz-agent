from engine.gambar import *

JAKET, GELAP = "#E8743B", "#C95A26"


def _helm(c, belakang):
    if belakang:
        el(c, 0, -10, 106, 102, JAKET)
        box(c, -100, 8, 200, 16, "#FFF3DB")
        return
    c.new_path()
    c.move_to(-106, 26)
    c.curve_to(-122, -96, -56, -128, 0, -126)
    c.curve_to(56, -128, 122, -96, 106, 26)
    c.line_to(84, 26)
    c.curve_to(88, -30, 60, -52, 0, -52)
    c.curve_to(-60, -52, -88, -30, -84, 26)
    c.close_path()
    col(c, JAKET)
    c.fill()
    box(c, -13, -126, 26, 74, "#FFF3DB")
    line(c, [(-82, -40), (0, -58), (82, -40)], GELAP, 12)


def _peci_rambut(c, belakang):
    if belakang:
        el(c, 0, -4, 97, 93, TINTA)
        return
    c.new_path()
    c.arc(0, -18, 94, pi, 2 * pi)
    c.curve_to(60, -58, -60, -58, -94, -18)
    col(c, TINTA)
    c.fill()


def jaket(c, belakang):
    box(c, -140, 92, 280, 26, "#FFF3DB")
    if belakang:
        text(c, "OJEK", 0, 78, 42, "#FFF3DB")
        return
    line(c, [(0, 12), (0, 250)], GELAP, 7)
    for q in (-1, 1):
        poly(c, [(0, 14), (q * 46, 0), (q * 36, 40)], GELAP)


_D = dict(kulit="#9A6542", bayang="#7E4F31", baju=JAKET, baju2=GELAP, celana="#3A3F52", T=208, w=88, kaki=190,
          dewasa=True, motif=jaket)
VARIAN = {"helm": dict(_D, rambut=_helm), "biasa": dict(_D, rambut=_peci_rambut)}
SUARA = {"piper": dict(nada=-1.5, tempo=1.06), "gemini": dict(voice="Algenib")}
