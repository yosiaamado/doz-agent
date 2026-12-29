import importlib.util
import os

from engine.gambar import *

_k = importlib.util.spec_from_file_location("kit_kaus", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "kaus_kambing.py"))
_kaus = importlib.util.module_from_spec(_k)
_k.loader.exec_module(_kaus)

KULIT = "#A9714A"


def rambut(c, belakang):
    if belakang:
        el(c, 0, -6, 99, 95, TINTA)
        for i in range(12):
            a = i * pi / 6
            el(c, 84 * cos(a), -12 + 80 * sin(a), 28, 28, TINTA)
        return
    el(c, 0, 0, 94, 90, KULIT)  # clean-shaven
    for i in range(10):
        a = pi + pi * i / 9
        el(c, 90 * cos(a), -30 + 82 * sin(a), 31, 31, TINTA)
    for i in range(6):
        el(c, -66 + i * 26, -70 - 6 * (i % 2), 24, 22, TINTA)
    for q in (-1, 1):  # glasses, drawn before the eyes
        el(c, q * 37, 8, 34, 32, "#F4F8FF", .55)
        c.new_path()
        c.arc(q * 37, 8, 33, 0, 2 * pi)
        garis(c, "#D9432F", 7)
        line(c, [(q * 70, 4), (q * 90, 0)], "#D9432F", 7)
    line(c, [(-5, 4), (5, 4)], "#D9432F", 7)


def flanel(c, belakang):
    for i in range(-3, 4):
        box(c, i * 40 - 8, 0, 16, 260, "#7E2B33", 0, .55)
    for i in range(7):
        box(c, -140, 16 + i * 40, 280, 14, "#7E2B33", 0, .55)
    if not belakang:
        poly(c, [(-34, 0), (34, 0), (26, 250), (-26, 250)], "#F4E6B8")
        el(c, 0, 90, 13, 16, "#7E2B33")  # a bug; no lettering, clothes are mirrored when he faces left
        for y in (80, 90, 100):
            line(c, [(-20, y), (20, y)], "#7E2B33", 3)


VARIAN = {
    "biasa": dict(kulit=KULIT, bayang="#8E5A38", baju="#C4515A", baju2="#A53F49", celana="#4B4038",
                  T=205, w=92, kaki=190, dewasa=True, rambut=rambut, motif=flanel),
    "kambing": dict(kulit=KULIT, bayang="#8E5A38", baju=_kaus.WARNA, baju2=_kaus.GELAP, celana="#4B4038",
                    T=205, w=92, kaki=190, dewasa=True, rambut=rambut, motif=_kaus.di_badan()),
}
SUARA = {"piper": dict(nada=3, tempo=1.12), "gemini": dict(voice="Fenrir")}
