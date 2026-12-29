import importlib.util
import os

from engine.gambar import *


def _muat(nama):
    s = importlib.util.spec_from_file_location("kit_" + nama, os.path.join(os.path.dirname(os.path.abspath(__file__)), nama + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_dito, _rian = _muat("dito"), _muat("rian")
KULIT, UBAN = _dito.KULIT, "#B4AEB2"


def _kacamata(c, warna):
    for q in (-1, 1):
        el(c, q * 37, 8, 32, 30, "#F4F8FF", .5)
        c.new_path()
        c.arc(q * 37, 8, 31, 0, 2 * pi)
        garis(c, warna, 6)
        line(c, [(q * 68, 4), (q * 90, 0)], warna, 6)
    line(c, [(-7, 4), (7, 4)], warna, 6)


def rambut_ibu(c, belakang):
    """Grey curls pulled back, round glasses like Dito's, a jasmine string over the bun."""
    if belakang:
        el(c, 0, -8, 96, 92, UBAN)
        return
    el(c, 0, 0, 92, 90, KULIT)
    for i in range(9):
        a = pi + pi * i / 8
        el(c, 84 * cos(a), -30 + 70 * sin(a), 24, 24, UBAN if i % 2 else "#8E878C")
    for i in range(5):
        el(c, -52 + i * 26, -76, 20, 15, UBAN if i % 2 else "#8E878C")
    for q in (-1, 1):
        el(c, q * 92, 38, 7, 7, "#F0B429")
    _kacamata(c, "#A8536A")


def sanggul_ibu(c):
    el(c, 0, -112, 48, 38, "#8E878C")
    _rian.melati(c, [(-44, -104), (-24, -138), (0, -146), (24, -138), (44, -104)], 7)


def rambut_istri(c, belakang):
    """The bride: smooth black hair, gold hairpins like small flowers, jasmine down one side."""
    kulit = "#DDA673"
    if belakang:
        el(c, 0, -4, 97, 94, TINTA)
        return
    el(c, 0, 0, 92, 90, kulit)
    c.new_path()
    c.move_to(-94, 34)
    c.curve_to(-112, -78, -56, -112, 0, -108)
    c.curve_to(56, -112, 112, -78, 94, 34)
    c.curve_to(88, -28, 56, -56, 0, -66)
    c.curve_to(-56, -56, -88, -28, -94, 34)
    col(c, TINTA)
    c.fill()
    _rian.melati(c, [(88, -40), (100, 20), (98, 100), (104, 150)], 8)


def sanggul_istri(c):
    el(c, 0, -112, 52, 40, TINTA)
    for i in range(5):
        x, y = -56 + i * 28, -150 - 26 * sin(pi * (i + .5) / 5)
        line(c, [(x * .6, -112), (x, y)], "#C98F2B", 4)
        for a in range(5):
            el(c, x + 9 * cos(a * 2 * pi / 5), y + 9 * sin(a * 2 * pi / 5), 6, 6, "#F0B429")
        el(c, x, y, 5, 5, "#D9432F")


def rambut_ayah(c, belakang):
    """Dito twenty-five years older: his curls with grey in them, a moustache, the same round glasses."""
    if belakang:
        return el(c, 0, -6, 97, 93, "#5E5559")
    el(c, 0, 0, 94, 90, KULIT)
    for i in range(10):
        a = pi + pi * i / 9
        el(c, 88 * cos(a), -30 + 76 * sin(a), 27, 27, UBAN if i in (0, 1, 8, 9) else "#5E5559")
    for i in range(6):
        el(c, -62 + i * 25, -76 - 5 * (i % 2), 21, 17, "#5E5559" if i % 3 else UBAN)
    line(c, [(-26, 36), (-10, 29), (0, 31), (10, 29), (26, 36)], "#5E5559", 12)
    _kacamata(c, "#4B3A33")


def _kebaya(warna, kulit):
    def motif(c, belakang):
        if not belakang:
            poly(c, [(-30, 0), (30, 0), (0, 74)], kulit)
            for q in (-1, 1):
                line(c, [(q * 32, 0), (0, 78)], "#E3B65A", 8)
            line(c, [(0, 78), (0, 190)], "#E3B65A", 6)
            for x, y in ((-54, 74), (-38, 124), (-64, 160), (44, 118), (58, 74), (50, 164)):
                for a in range(5):
                    el(c, x + 8 * cos(a * 2 * pi / 5), y + 8 * sin(a * 2 * pi / 5), 5, 5, warna)
        box(c, -140, 194, 280, 180, "#6A4128")
        for i in range(8):
            for j in range(5):
                x, y = -118 + i * 34 + (j % 2) * 17, 216 + j * 27
                poly(c, [(x, y - 10), (x + 10, y), (x, y + 10), (x - 10, y)], "#E0B070")
        box(c, -140, 186, 280, 14, "#F0B429")
    return motif


def _kemeja(c, belakang):
    if not belakang:
        poly(c, [(-22, 0), (22, 0), (0, 42)], KULIT)
        for q in (-1, 1):
            poly(c, [(0, 48), (q * 12, 0), (q * 48, 2), (q * 32, 42)], "#FFF9EC")
        line(c, [(0, 48), (0, 300)], "#A9BDA0", 5)
        box(c, 30, 74, 48, 44, "#B7CBAE", 4)


_G = dict(dewasa=True, gaun=True, bulu_mata=True, T=300, kaki=95, celana="#6A4128")
VARIAN = {
    "ibu": dict(_G, kulit=KULIT, bayang="#8E5A38", baju="#2F8078", baju2="#276D66", w=80, rambut=rambut_ibu, sanggul=sanggul_ibu, motif=_kebaya("#BFE3D8", KULIT)),
    "ibu_duduk": dict(_G, kulit=KULIT, bayang="#8E5A38", baju="#2F8078", baju2="#276D66", w=80, rambut=rambut_ibu, sanggul=sanggul_ibu, motif=_kebaya("#BFE3D8", KULIT)),
    "istri": dict(_G, kulit="#DDA673", bayang="#BC8450", baju=_rian.GADING, baju2=_rian.GADING2, w=74, rambut=rambut_istri, sanggul=sanggul_istri, motif=_kebaya("#E3B65A", "#DDA673")),
    "ayah": dict(kulit=KULIT, bayang="#8E5A38", baju="#C9DBC0", baju2="#B0C5A6", celana="#4A4450", w=92, T=205, kaki=190, dewasa=True, rambut=rambut_ayah, motif=_kemeja),
}
VARIAN["ibu_duduk"].update(T=196)
SUARA = {}
