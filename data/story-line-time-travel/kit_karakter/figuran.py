import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_helm", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "helm.py"))
_helm_kit = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_helm_kit)
_t = importlib.util.spec_from_file_location("kit_sarung", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "sarung_hp.py"))
_sarung_kit = importlib.util.module_from_spec(_t)
_t.loader.exec_module(_sarung_kit)


def _topi(c, belakang):
    box(c, -76, -112, 152, 48, "#26283A", 14)
    poly(c, [(-128, -112), (0, -154), (128, -112), (0, -74)], "#33364C")
    poly(c, [(-128, -112), (0, -74), (128, -112), (128, -105), (0, -66), (-128, -105)], "#1D1F2E")
    if not belakang:
        line(c, [(0, -114), (92, -100), (96, -40)], "#F0B429", 6)


def _pendek(kulit, warna):
    def rambut(c, belakang):
        if belakang:
            el(c, 0, -4, 97, 94, warna)
        else:
            el(c, 0, 0, 94, 90, kulit)
            box(c, -94, -84, 188, 46, warna, 22)
            for q in (-1, 1):
                el(c, q * 90, -22, 13, 34, warna)
        _topi(c, belakang)
    return rambut


def _panjang(kulit, warna):
    def rambut(c, belakang):
        if belakang:
            box(c, -104, -100, 208, 260, warna, 80)
        else:
            el(c, 0, 0, 94, 90, kulit)
            box(c, -94, -84, 188, 44, warna, 22)
            for q in (-1, 1):
                box(c, q * 92 - 20, -70, 40, 120, warna, 20)
        _topi(c, belakang)
    return rambut


def _belakang_panjang(warna):
    return lambda c: box(c, -112, -80, 224, 230, warna, 60)


def _toga(warna):
    def motif(c, belakang):
        if belakang:
            return
        for q in (-1, 1):
            poly(c, [(q * 20, 0), (q * 58, 0), (q * 34, 350), (q * 4, 350)], warna)
        poly(c, [(-22, 0), (22, 0), (0, 52)], "#FFFFFF")
    return motif


def _mbak(c, belakang):
    """Office worker: shoulder-length hair, side parting, small earrings."""
    if belakang:
        box(c, -104, -100, 208, 230, "#33201C", 80)
        return
    c.new_path()
    c.move_to(-94, 40)
    c.curve_to(-124, -70, -70, -118, 4, -112)
    c.curve_to(76, -116, 122, -66, 94, 40)
    c.curve_to(92, -8, 80, -34, 58, -54)
    c.curve_to(20, -34, -30, -34, -54, -66)
    c.curve_to(-72, -40, -88, -10, -94, 40)
    col(c, "#33201C")
    c.fill()
    for q in (-1, 1):
        el(c, q * 92, 40, 7, 7, "#F0B429")


def _mbak_rapi(c, belakang):
    if not belakang:
        el(c, 0, 0, 94, 90, "#E3A877")
    _mbak(c, belakang)


def _mbak_belakang(c):
    box(c, -112, -60, 224, 182, "#33201C", 56)


def _blus(c, belakang):
    if belakang:
        return
    poly(c, [(-26, 0), (26, 0), (0, 58)], "#E3A877")
    for q in (-1, 1):
        poly(c, [(q * 10, 0), (q * 44, 0), (0, 74)], "#FFFFFF")
    line(c, [(-40, 4), (-6, 120)], "#3F7FBF", 6)  # lanyard
    line(c, [(40, 4), (6, 120)], "#3F7FBF", 6)
    box(c, -22, 116, 44, 56, "#FFF9EC", 6)
    box(c, -12, 128, 24, 20, "#8FC7D8", 3)


def _mas_rapi(c, belakang):
    """Office worker: short hair combed up, round glasses."""
    if belakang:
        el(c, 0, -6, 97, 92, "#33201C")
        return
    el(c, 0, 0, 94, 90, "#C98A5B")
    c.new_path()
    c.move_to(-94, -4)
    c.curve_to(-104, -84, -72, -118, -20, -126)
    c.curve_to(40, -138, 108, -96, 94, -4)
    c.curve_to(88, -40, 66, -62, 30, -66)
    c.curve_to(-20, -72, -74, -60, -94, -4)
    col(c, "#33201C")
    c.fill()


def _helm_sopir(c, belakang):
    if not belakang:
        c.new_path()  # moustache
        c.move_to(-34, 38)
        c.curve_to(-20, 22, -6, 26, 0, 32)
        c.curve_to(6, 26, 20, 22, 34, 38)
        c.curve_to(16, 36, 8, 38, 0, 38)
        c.curve_to(-8, 38, -16, 36, -34, 38)
        col(c, TINTA)
        c.fill()
        for q in (-1, 1):
            line(c, [(q * 88, 20), (q * 62, 74)], "#3A2A2A", 8)
    _helm_kit.cangkang(c, "#E8743B", "#C95A26", "GOJAG", "#FFFFFF", belakang=belakang)


def _jaket_sopir(c, belakang):
    box(c, -140, 92, 280, 26, "#FFF3DB")
    if not belakang:
        line(c, [(0, 12), (0, 250)], "#C95A26", 7)
        for q in (-1, 1):
            poly(c, [(0, 14), (q * 46, 0), (q * 36, 40)], "#C95A26")


def _jaket_sarung(c, belakang):
    """The jacket with Ibu's pouch hanging from the neck."""
    _jaket_sopir(c, belakang)
    if not belakang:
        c.save()
        c.translate(0, 134)
        c.scale(.72, .72)
        _sarung_kit.kantong(c, "leher", True, False)
        c.restore()


_D = dict(baju="#2B2E42", baju2="#3A3E58", celana="#1F2232", T=300, kaki=95, gaun=True, dewasa=True)
VARIAN = {
    "wisudawan": dict(_D, kulit="#E3A877", bayang="#C4885A", w=84, rambut=_pendek("#E3A877", TINTA), motif=_toga("#57A96C")),
    "wisudawati": dict(_D, kulit="#C98A5B", bayang="#AC7146", w=74, bulu_mata=True, rambut=_panjang("#C98A5B", "#4B2E20"),
                       sanggul=_belakang_panjang("#4B2E20"), motif=_toga("#E58A7B")),
    "mbak": dict(kulit="#E3A877", bayang="#C4885A", baju="#F0C95C", baju2="#D6AC3E", celana="#3B3F52", w=74, T=204, kaki=190,
                 dewasa=True, bulu_mata=True, rambut=_mbak_rapi, sanggul=_mbak_belakang, motif=_blus),
    "mas": dict(kulit="#C98A5B", bayang="#AC7146", baju="#8FC7D8", baju2="#6FA8BC", celana="#3B3F52", w=84, T=208, kaki=192,
                dewasa=True, rambut=_mas_rapi, motif=_blus),
    "sopir": dict(kulit="#C98A5B", bayang="#AC7146", baju="#E8743B", baju2="#C95A26", celana="#3A3F52", w=86, T=206, kaki=190,
                  dewasa=True, rambut=_helm_sopir, motif=_jaket_sopir),
}
VARIAN["sopir_sarung"] = dict(VARIAN["sopir"], motif=_jaket_sarung)
for _i, (_k, _b) in enumerate((("#9A6542", "#7E4F31"), ("#E3A877", "#C4885A"), ("#7E5236", "#643E28"))):  # other faces, without and with the pouch
    VARIAN[f"sopir{_i + 2}"] = dict(VARIAN["sopir"], kulit=_k, bayang=_b, w=(80, 92, 84)[_i])
    VARIAN[f"sopir_sarung{_i + 2}"] = dict(VARIAN["sopir_sarung"], kulit=_k, bayang=_b, w=(80, 92, 84)[_i])


def _toko_rambut(jenis, kulit):
    """Shopkeepers, one trait each: a pink headband, a bald head with a moustache, a straw hat."""
    def rambut(c, belakang):
        if belakang:
            return el(c, 0, -4, 97, 93, TINTA)
        el(c, 0, 0, 94, 90, kulit)
        if jenis == "bando":
            c.new_path()
            c.move_to(-96, 60)
            c.curve_to(-128, -70, -70, -116, 0, -112)
            c.curve_to(70, -116, 128, -70, 96, 60)
            c.curve_to(92, 0, 84, -30, 66, -50)
            c.curve_to(20, -40, -20, -40, -66, -50)
            c.curve_to(-84, -30, -92, 0, -96, 60)
            col(c, "#33201C")
            c.fill()
            line(c, [(-86, -58), (-40, -88), (0, -94), (40, -88), (86, -58)], "#E58A7B", 20)
        elif jenis == "botak":
            for q in (-1, 1):
                el(c, q * 90, -4, 11, 26, "#6B5A56")
            el(c, -30, -66, 22, 10, "#FFFFFF", .3)
            line(c, [(-34, 34), (0, 27), (34, 34)], "#6B5A56", 13)
        else:
            for q in (-1, 1):
                el(c, q * 90, -14, 12, 26, TINTA)
            c.new_path()
            c.move_to(-76, -40)
            c.curve_to(-70, -134, 70, -134, 76, -40)
            col(c, "#E3C27A")
            c.fill()
            el(c, 0, -42, 142, 20, "#D0AB5E")
            box(c, -75, -66, 150, 18, "#3FA66B", 4)
    return rambut


def _toko_baju(warna):
    def motif(c, belakang):
        if not belakang:
            box(c, -58, 60, 116, 260, warna, 12)
            for q in (-1, 1):
                line(c, [(q * 48, 66), (q * 54, 0)], warna, 12)
    return motif


for _n, _j, _k, _b, _w1, _w2, _c in (("penjual_laundry", "bando", "#D99A68", "#BC7D4E", "#8FC7D8", "#6FA8BC", "#FFF9EC"),
                                     ("penjual_cukur", "botak", "#9A6542", "#7E4F31", "#FFF9EC", "#D8CDB8", "#D9432F"),
                                     ("penjual_sayur", "topi", "#E3A877", "#C4885A", "#C79BB0", "#A97C93", "#3FA66B")):
    VARIAN[_n] = dict(kulit=_k, bayang=_b, baju=_w1, baju2=_w2, celana="#3A3F52", w=84, T=205, kaki=190, bulu_mata=_j == "bando",
                      rambut=_toko_rambut(_j, _k), motif=_toko_baju(_c))
_d = importlib.util.spec_from_file_location("kit_dito", os.path.join(os.path.dirname(os.path.abspath(__file__)), "dito.py"))
_dito = importlib.util.module_from_spec(_d)
_d.loader.exec_module(_dito)


def _kebaya_tamu(warna):
    def motif(c, belakang):
        if not belakang:
            poly(c, [(-28, 0), (28, 0), (0, 70)], "#E3A877")
            for q in (-1, 1):
                line(c, [(q * 30, 0), (0, 74)], "#FFF3DB", 7)
        box(c, -140, 196, 280, 180, "#5A3A2A")
        for i in range(8):
            for j in range(4):
                x, y = -118 + i * 34 + (j % 2) * 17, 220 + j * 27
                poly(c, [(x, y - 9), (x + 9, y), (x, y + 9), (x - 9, y)], warna)
        box(c, -140, 188, 280, 13, "#F0B429")
    return motif


def _seragam_sapu(c, belakang):
    if not belakang:
        line(c, [(0, 12), (0, 250)], "#5E6B7A", 6)
        box(c, 24, 70, 44, 34, "#FFF9EC", 4)
        for q in (-1, 1):
            poly(c, [(0, 40), (q * 8, 0), (q * 48, 0), (q * 32, 40)], "#A9B6C4")


VARIAN["tamu_pria"] = dict(VARIAN["mas"], baju="#8E3B46", baju2="#74303A", motif=_dito.batik("#F0C27A", "#5E2630"))
VARIAN["tamu_pria2"] = dict(VARIAN["penjual_cukur"], baju="#3F7358", baju2="#335E48", motif=_dito.batik("#E9D49A", "#27493A"))
VARIAN["tamu_wanita"] = dict(VARIAN["mbak"], baju="#B66BA0", baju2="#97568A", celana="#5A3A2A", T=300, kaki=95, gaun=True, motif=_kebaya_tamu("#E0B070"))
VARIAN["penyapu"] = dict(VARIAN["penjual_cukur"], baju="#8FA0B2", baju2="#788A9C", motif=_seragam_sapu)
SUARA = {"piper": dict(nada=2, tempo=1.05), "gemini": dict(voice="Puck"), "varian": {"mbak": {"gemini": dict(voice="Leda")}, "sopir": {"gemini": dict(voice="Iapetus")}}}
