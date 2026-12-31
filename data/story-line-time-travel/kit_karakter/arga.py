import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_helm", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "helm.py"))
_helm_kit = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_helm_kit)
_k = importlib.util.spec_from_file_location("kit_kaus", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "kaus_kambing.py"))
_kaus = importlib.util.module_from_spec(_k)
_k.loader.exec_module(_kaus)

KULIT, BAYANG = "#D99A68", "#BC7D4E"


def _belakang(c):
    el(c, 0, -4, 98, 95, TINTA)
    for x in (-52, -18, 18, 52):
        el(c, x, 76, 22, 20, TINTA)


def _poni(c):
    """Side-swept fringe: the shape that makes him Arga in every year."""
    col(c, TINTA)
    c.new_path()
    c.move_to(-95, 2)
    c.curve_to(-116, -86, -58, -122, 4, -116)
    c.curve_to(70, -122, 112, -78, 95, 2)
    c.curve_to(90, -24, 82, -42, 66, -56)
    c.curve_to(30, -40, -22, -44, -48, -66)
    c.curve_to(-66, -48, -86, -28, -95, 2)
    c.fill()
    c.new_path()
    c.move_to(-50, -96)
    c.curve_to(-34, -146, 34, -152, 74, -122)
    c.curve_to(48, -122, 44, -108, 40, -96)
    c.close_path()
    c.fill()


def rambut_muda(c, belakang):
    if belakang:
        return _belakang(c)
    el(c, 0, 0, 94, 90, KULIT)  # `dewasa` gives long trousers but also a beard; he has none yet
    _poni(c)
    for q in (-1, 1):
        el(c, q * 91, -8, 13, 30, TINTA)


def rambut_helm(c, belakang):
    """A passenger: the helmet Dito painted, which Bang Jaka bought in episode 2; the fringe still shows."""
    if not belakang:
        el(c, 0, 0, 94, 90, KULIT)
        c.save()
        c.rectangle(-94, -74, 188, 160)
        c.clip()
        _poni(c)
        c.restore()
        for q in (-1, 1):
            line(c, [(q * 88, 20), (q * 62, 74)], "#3A2A2A", 8)
    _helm_kit.cangkang(c, "#FFF3DB", "#D9C49C", "DITOJEK", "#2F6FB5", cat=True, belakang=belakang)


def rambut_lelah(c, belakang):
    if belakang:
        return _belakang(c)
    _poni(c)
    for q in (-1, 1):
        line(c, [(q * 91, -26), (q * 92, -4)], "#8D8488", 9)
        line(c, [(q * 24, 33), (q * 46, 35)], BAYANG, 5, .8)  # bags under the eyes


def rambut_wisuda(c, belakang):
    rambut_muda(c, belakang)
    box(c, -76, -112, 152, 48, "#26283A", 14)
    poly(c, [(-128, -112), (0, -154), (128, -112), (0, -74)], "#33364C")
    poly(c, [(-128, -112), (0, -74), (128, -112), (128, -105), (0, -66), (-128, -105)], "#1D1F2E")
    if not belakang:
        line(c, [(0, -114), (92, -100), (96, -52)], "#F0B429", 5)
        line(c, [(96, -52), (96, -30)], "#F0B429", 13)


def kemeja_kantor(c, belakang):
    if belakang:
        return
    line(c, [(0, 20), (0, 240)], "#9FB3C8", 4)
    for q in (-1, 1):
        poly(c, [(0, 20), (q * 44, 0), (q * 38, 40)], "#E4EDF5")
        line(c, [(q * 34, 8), (0, 112)], "#D9534F", 7)
    box(c, -27, 108, 54, 70, "#FFF9EC", 6)
    el(c, 0, 132, 11, 12, KULIT)
    box(c, -16, 154, 32, 6, "#8A93A5", 3)


def hoodie(c, belakang):
    if belakang:
        el(c, 0, 18, 66, 46, "#23655F")
        return
    el(c, 0, 6, 66, 26, "#23655F")
    for q in (-1, 1):
        line(c, [(q * 20, 26), (q * 23, 82)], "#FFF3DB", 6)
    text(c, "<>", 0, 134, 42, "#FFE08A")
    poly(c, [(-46, 160), (46, 160), (62, 212), (-62, 212)], "#23655F")


def raglan(c, belakang):
    """At home: cream T-shirt with green sleeves and a green collar."""
    if belakang:
        return
    c.new_path()
    c.arc(0, -4, 44, .1, pi - .1)
    garis(c, "#2F8078", 13)
    text(c, "2015", 0, 128, 52, "#2F8078")
    line(c, [(-52, 146), (52, 146)], "#F0B429", 7)


def toga(c, belakang):
    if belakang:
        return
    for q in (-1, 1):
        poly(c, [(q * 20, 0), (q * 58, 0), (q * 34, 350), (q * 4, 350)], "#3F7FBF")
    poly(c, [(-22, 0), (22, 0), (0, 52)], "#FFFFFF")
    line(c, [(0, 22), (0, 52)], "#D9432F", 11)


def blazer(c, belakang):
    if belakang:
        line(c, [(0, 130), (0, 240)], "#1C2338", 4)
        return
    poly(c, [(-42, 0), (42, 0), (0, 142)], "#FFF9EC")
    for q in (-1, 1):
        poly(c, [(q * 36, 0), (q * 60, 10), (q * 52, 62), (0, 146)], "#3D486B")
    line(c, [(0, 146), (0, 240)], "#1C2338", 4)
    el(c, 11, 166, 5, 5, "#F0B429")


def seragam(c, belakang):
    """School uniform: white shirt, grey tie, badge."""
    if belakang:
        return
    for q in (-1, 1):
        poly(c, [(0, 22), (q * 46, 0), (q * 38, 44)], "#E4EAF0")
    poly(c, [(-11, 24), (11, 24), (16, 130), (0, 150), (-16, 130)], "#6F7787")
    box(c, 30, 74, 34, 38, "#F0B429", 5)
    box(c, -90, 196, 180, 16, "#23233A")


def kurir(c, belakang):
    """2024: the courier's jacket of RANTANG, mustard with a cream band."""
    box(c, -140, 112, 280, 30, "#FFF3DB")
    text(c, "RANTANG", 0, 136, 27, "#2F8078")
    if belakang:
        return
    line(c, [(0, 14), (0, 112)], "#B9821A", 6)
    line(c, [(0, 142), (0, 250)], "#B9821A", 6)
    for q in (-1, 1):
        poly(c, [(0, 16), (q * 46, 0), (q * 38, 42)], "#B9821A")


_D = dict(kulit=KULIT, bayang=BAYANG, w=82, T=212, kaki=205, dewasa=True)
VARIAN = {
    "lulusan": dict(_D, baju="#2F8078", baju2="#276D66", celana="#3E5077", rambut=rambut_muda, motif=hoodie),
    "helm": dict(_D, baju="#2F8078", baju2="#276D66", celana="#3E5077", rambut=rambut_helm, motif=hoodie),
    "wisuda": dict(_D, baju="#2B2E42", baju2="#1F2232", celana="#1F2232", T=330, kaki=85, gaun=True,
                   rambut=rambut_wisuda, motif=toga),
    "kaos": dict(_D, baju="#F6E7C8", baju2="#2F8078", celana="#3E5077", rambut=rambut_muda, motif=raglan),
    "sekolah": dict(_D, baju="#FFFFFF", baju2="#D5DDE6", celana="#7B8494", rambut=rambut_muda, motif=seragam),
    "bos": dict(_D, baju="#2B3450", baju2="#222A42", celana="#222A42", rambut=rambut_muda, motif=blazer),
    "kurir": dict(_D, baju="#E9A92B", baju2="#CF901C", celana="#3E5077", rambut=rambut_muda, motif=kurir),
    "kambing": dict(_D, baju=_kaus.WARNA, baju2=_kaus.GELAP, celana="#3E5077", rambut=rambut_muda, motif=_kaus.di_badan()),
    "tua": dict(_D, baju="#C3D3E2", baju2="#A9BDD0", celana="#3B3F52", rambut=rambut_lelah, motif=kemeja_kantor),
}
SUARA = {
    "piper": dict(nada=1.5, tempo=1.05),
    "gemini": dict(voice="Puck"),
    "varian": {"tua": {"piper": dict(nada=-1, tempo=.98), "gemini": dict(voice="Umbriel")}},
}
