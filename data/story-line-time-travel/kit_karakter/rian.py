import importlib.util
import os

from engine.gambar import *

_d = importlib.util.spec_from_file_location("kit_dito", os.path.join(os.path.dirname(os.path.abspath(__file__)), "dito.py"))
_dito = importlib.util.module_from_spec(_d)
_d.loader.exec_module(_dito)

KULIT, GADING, GADING2, EMAS = _dito.KULIT, "#F4E9CF", "#DCCBA2", "#C98F2B"


def rambut(c, belakang):
    """Dito's curls, shorter and combed for the day; no glasses."""
    if belakang:
        el(c, 0, -8, 97, 92, TINTA)
        for i in range(12):
            a = i * pi / 6
            el(c, 80 * cos(a), -14 + 76 * sin(a), 22, 22, TINTA)
        return
    el(c, 0, 0, 94, 90, KULIT)
    for i in range(10):
        a = pi + pi * i / 9
        el(c, 86 * cos(a), -26 + 78 * sin(a), 24, 24, TINTA)
    for i in range(6):
        el(c, -62 + i * 24, -78 - 5 * (i % 2), 20, 17, TINTA)


def melati(c, titik, r=7):
    """A string of jasmine along a list of points."""
    for (x0, y0), (x1, y1) in zip(titik, titik[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / (r * 1.5)))
        for i in range(n):
            x, y = lerp(x0, x1, i / n), lerp(y0, y1, i / n)
            el(c, x, y + 2, r, r, "#CFC8A8")
            el(c, x, y, r, r, "#FFFFFF")


def beskap(c, belakang):
    """Ivory groom's jacket with a stand-up collar and gold edge, a long jasmine garland, batik at the waist."""
    box(c, -140, 178, 280, 80, "#6A4128")
    for i in range(8):
        for j in range(3):
            x, y = -118 + i * 34 + (j % 2) * 17, 194 + j * 20
            poly(c, [(x, y - 8), (x + 8, y), (x, y + 8), (x - 8, y)], "#E0B070")
    box(c, -140, 170, 280, 12, EMAS)
    if belakang:
        return
    for q in (-1, 1):
        poly(c, [(q * 4, 26), (q * 4, 0), (q * 40, -8), (q * 34, 18)], EMAS)
    line(c, [(0, 20), (0, 168)], EMAS, 7)
    for y in (52, 88, 124):
        el(c, 14, y, 6, 6, EMAS)
    melati(c, [(-46, 0), (-52, 60), (-40, 124), (-16, 158), (16, 158), (40, 124), (52, 60), (46, 0)])
    el(c, 0, 164, 13, 13, "#D9432F")
    el(c, 0, 164, 6, 6, "#F0B429")


VARIAN = {
    "pengantin": dict(kulit=KULIT, bayang="#8E5A38", baju=GADING, baju2=GADING2, celana="#3A2A26",
                      T=205, w=84, kaki=190, dewasa=True, rambut=rambut, motif=beskap),
}
SUARA = {"piper": dict(nada=4, tempo=1.08), "gemini": dict(voice="Achird")}
