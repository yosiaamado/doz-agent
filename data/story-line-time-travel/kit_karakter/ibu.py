import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_helm", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "helm.py"))
_helm_kit = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_helm_kit)


def sanggul(c):
    el(c, 34, -116, 46, 42, TINTA)
    el(c, 34, -112, 30, 26, "#3A272B")


def rambut(c, belakang):
    if belakang:
        c.new_path()
        c.save()
        c.scale(1.03, 1)
        c.arc(0, -2, 95, 0, 2 * pi)
        c.restore()
        col(c, TINTA)
        c.fill()
        el(c, 0, -60, 50, 46, "#3A272B")
        return
    c.new_path()
    c.move_to(-96, 18)
    c.curve_to(-112, -84, -52, -108, 0, -106)
    c.curve_to(56, -108, 112, -80, 96, 18)
    c.curve_to(92, -26, 70, -50, 18, -66)
    c.curve_to(-8, -40, -70, -36, -96, 18)
    col(c, TINTA)
    c.fill()


def bunga(c, belakang):
    for i in range(6):
        for j in range(13):
            x, y = -105 + i * 42 + (j % 2) * 21, 30 + j * 36
            for a in range(4):
                el(c, x + 7 * cos(a * pi / 2 + .78), y + 7 * sin(a * pi / 2 + .78), 5, 5, "#F6C66A")


UBAN = "#A9A3A6"


def _garis_umur(c):
    for q in (-1, 1):
        line(c, [(q * 25, 33), (q * 45, 35)], "#C98A5B", 4, .8)
        for y in (0, 11):
            line(c, [(q * 64, 4 + y), (q * 76, y)], "#C98A5B", 4, .8)


def rambut_wisuda(c, belakang):
    """The same hair about fifteen years later: grey at the parting and the temples."""
    rambut(c, belakang)
    if belakang:
        return
    c.new_path()
    c.move_to(18, -70)
    c.curve_to(-10, -52, -58, -44, -84, -10)
    garis(c, UBAN, 7)
    c.new_path()
    c.move_to(26, -76)
    c.curve_to(58, -66, 80, -50, 88, -16)
    garis(c, UBAN, 7)
    _garis_umur(c)


def sanggul_wisuda(c):
    sanggul(c)
    for i in range(5):
        a = i * 2 * pi / 5
        el(c, 78 + 9 * cos(a), -118 + 9 * sin(a), 8, 8, "#FFF9EC")
    el(c, 78, -118, 6, 6, "#F0B429")


def rambut_helm(c, belakang):
    if not belakang:
        for q in (-1, 1):
            box(c, q * 86 - 12, -30, 24, 74, TINTA, 12)
            line(c, [(q * 84, 22), (q * 56, 78)], "#3A2A2A", 8)
        _garis_umur(c)
    _helm_kit.cangkang(c, "#E8743B", "#C95A26", "GOJAG", "#FFFFFF", belakang=belakang)


def kebaya(c, belakang):
    """Graduation day: lace blouse over a batik cloth to the ankles."""
    if not belakang:
        poly(c, [(-30, 0), (30, 0), (0, 74)], "#E3A877")
        for q in (-1, 1):
            line(c, [(q * 32, 0), (0, 78)], "#FFF3DB", 8)
        line(c, [(0, 78), (0, 196)], "#FFF3DB", 6)
        for y in (100, 134, 168):
            el(c, 0, y, 7, 7, "#F0B429")
        for x, y in ((-58, 70), (-40, 122), (-66, 164), (44, 116), (60, 70), (52, 168)):
            for a in range(4):
                el(c, x + 7 * cos(a * pi / 2 + .78), y + 7 * sin(a * pi / 2 + .78), 5, 5, "#FFF3DB", .85)
    box(c, -140, 198, 280, 180, "#7A4B34")
    for i in range(8):
        for j in range(5):
            x, y = -118 + i * 34 + (j % 2) * 17, 218 + j * 27
            poly(c, [(x, y - 11), (x + 11, y), (x, y + 11), (x - 11, y)], "#E0B070")
            el(c, x, y, 4, 4, "#7A4B34")
    box(c, -140, 190, 280, 14, "#F0B429")


def blus_rumah(c, belakang):
    """An everyday blouse: collar, buttons, small dots."""
    for i in range(6):
        for j in range(8):
            el(c, -100 + i * 40 + (j % 2) * 20, 40 + j * 34, 4, 4, "#FFF3DB", .7)
    if belakang:
        return
    poly(c, [(-24, 0), (24, 0), (0, 50)], "#E3A877")
    for q in (-1, 1):
        poly(c, [(0, 56), (q * 12, 0), (q * 50, 4), (q * 34, 44)], "#FFF3DB")
    line(c, [(0, 56), (0, 300)], "#BC6480", 5)
    for y in (92, 138, 184):
        el(c, 0, y, 7, 7, "#FFF3DB")


_WISUDA = dict(kulit="#E3A877", bayang="#C98A5B", baju="#D97F98", baju2="#BC6480", celana="#7A4B34", w=78, T=330, kaki=66,
               gaun=True, bulu_mata=True, motif=kebaya)
_DASAR = dict(kulit="#E3A877", bayang="#C98A5B", baju="#B8405E", baju2="#96304B", celana="#96304B", w=82, kaki=60,
              gaun=True, bulu_mata=True, rambut=rambut, sanggul=sanggul, motif=bunga)
VARIAN = {
    "duduk": dict(_DASAR, T=300),
    "berdiri": dict(_DASAR, T=430),
    "kebaya": dict(_WISUDA, rambut=rambut_wisuda, sanggul=sanggul_wisuda),
    "rumah": dict(_WISUDA, T=250, rambut=rambut_wisuda, sanggul=sanggul, motif=blus_rumah),
    "rumah_berdiri": dict(_WISUDA, T=250, kaki=190, celana="#BC6480", rambut=rambut_wisuda, sanggul=sanggul, motif=blus_rumah),
    "kebaya_helm": dict(_WISUDA, rambut=rambut_helm),
    "kebaya_duduk": dict(_WISUDA, T=200, rambut=rambut_helm),
}
SUARA = {"piper": dict(nada=2, tempo=.94), "gemini": dict(voice="Vindemiatrix")}
