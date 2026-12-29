import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_helm", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "helm.py"))
_helm_kit = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_helm_kit)
_t = importlib.util.spec_from_file_location("kit_sarung", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "sarung_hp.py"))
_sarung_kit = importlib.util.module_from_spec(_t)
_t.loader.exec_module(_sarung_kit)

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


def _helm_gojag(c, belakang):
    if not belakang:
        for q in (-1, 1):
            line(c, [(q * 88, 20), (q * 62, 74)], "#3A2A2A", 8)
    _helm_kit.cangkang(c, JAKET, GELAP, "GOJAG", "#FFFFFF", belakang=belakang, strip="#FFF3DB" if belakang else "")


def jaket(c, belakang):
    box(c, -140, 92, 280, 26, "#FFF3DB")
    if belakang:
        text(c, "OJEK", 0, 78, 42, "#FFF3DB")
        return
    line(c, [(0, 12), (0, 250)], GELAP, 7)
    for q in (-1, 1):
        poly(c, [(0, 14), (q * 46, 0), (q * 36, 40)], GELAP)


def jaket_sarung(c, belakang, hp=True):
    """The jacket with Ibu's pouch hanging from the neck."""
    jaket(c, belakang)
    if not belakang:
        c.save()
        c.translate(0, 134)
        c.scale(.72, .72)
        _sarung_kit.kantong(c, "leher", hp, True)
        c.restore()


def _helm_ditojek(c, belakang):
    """The helmet Dito painted, which he bought in episode 2. Its visor: the property `kaca_helm`."""
    if not belakang:
        for q in (-1, 1):
            line(c, [(q * 88, 20), (q * 62, 74)], "#3A2A2A", 8)
    _helm_kit.cangkang(c, "#FFF3DB", "#D9C49C", "DITOJEK", "#2F6FB5", cat=True, belakang=belakang)


def jaket_sandal(c, belakang):
    """The jacket, and over his shoes bare feet in his wife's pink sandals. The torso's clip is lifted for the feet."""
    jaket(c, belakang)
    c.save()
    c.reset_clip()
    for q in (-1, 1):
        x, y = q * 58, _D["T"] + _D["kaki"] + 6
        box(c, x - 52, y - 4, 104, 26, "#FF5C9E", 13)
        el(c, x, y, 40, 20, _D["kulit"])
        if not belakang:
            line(c, [(x - 38, y + 4), (x, y - 14), (x + 38, y + 4)], "#FF5C9E", 13)
            for i in range(5):
                a = i * 2 * pi / 5 - pi / 2
                el(c, x + 14 * cos(a), y - 12 + 14 * sin(a), 10, 10, "#FFFFFF")
            el(c, x, y - 12, 8, 8, "#FFC93C")
    c.restore()


_D = dict(kulit="#9A6542", bayang="#7E4F31", baju=JAKET, baju2=GELAP, celana="#3A3F52", T=208, w=88, kaki=190,
          dewasa=True, motif=jaket)
VARIAN = {"helm": dict(_D, rambut=_helm), "biasa": dict(_D, rambut=_peci_rambut),
          "gojag": dict(_D, rambut=_helm_gojag),
          "sandal": dict(_D, rambut=_peci_rambut, motif=jaket_sandal),
          "sandal_helm": dict(_D, rambut=_helm_ditojek, motif=jaket_sandal),
          "gojag_sarung": dict(_D, rambut=_helm_gojag, motif=jaket_sarung),
          "gojag_sarung_kosong": dict(_D, rambut=_helm_gojag, motif=lambda c, b: jaket_sarung(c, b, False))}
SUARA = {"piper": dict(nada=-1.5, tempo=1.06), "gemini": dict(voice="Algenib")}
