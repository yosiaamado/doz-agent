import importlib.util
import os

from engine.gambar import *

_k = importlib.util.spec_from_file_location("kit_kaus", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "kaus_kambing.py"))
_kaus = importlib.util.module_from_spec(_k)
_k.loader.exec_module(_kaus)

KULIT = "#E3A877"


def _hijab(utama, gelap):
    def rambut(c, belakang):
        if belakang:
            el(c, 0, 0, 104, 102, utama)
            poly(c, [(-96, 30), (96, 30), (112, 168), (0, 196), (-112, 168)], utama)
            line(c, [(-40, 90), (0, 150), (40, 90)], gelap, 6, .6)
            return
        # the scarf first, then her face on top of it: also covers the ears and the beard shadow
        el(c, 0, -4, 108, 106, utama)
        poly(c, [(-104, 20), (104, 20), (108, 128), (30, 172), (-60, 160), (-110, 120)], utama)
        poly(c, [(-70, 74), (96, 60), (106, 126), (30, 170)], gelap, .55)
        el(c, 0, 6, 80, 82, gelap)
        el(c, 0, 10, 77, 78, KULIT)
    return rambut


def kancing(c, belakang):
    if not belakang:
        for i in range(5):
            el(c, 0, 118 + i * 44, 6, 6, "#FFF3DB")


def blazer(c, belakang):
    if not belakang:
        poly(c, [(-34, 0), (34, 0), (20, 380), (-20, 380)], "#FFF3DB")


_l = importlib.util.spec_from_file_location("kit_laras_celemek", os.path.join(os.path.dirname(os.path.abspath(__file__)), "laras.py"))
_laras = importlib.util.module_from_spec(_l)
_l.loader.exec_module(_laras)


def rantang(c, belakang):
    """2025: the same apron as Laras, a little longer, low enough for the hijab to leave its picture free."""
    c.save()
    c.translate(0, 62)
    c.scale(1.02, 1.08)
    _laras.rantang(c, belakang)
    c.restore()


_D = dict(kulit=KULIT, bayang="#C98A5B", w=74, T=300, kaki=100, dewasa=True, gaun=True, bulu_mata=True)
VARIAN = {
    "kampus": dict(_D, baju="#F0B94F", baju2="#D69E38", celana="#5A4668", rambut=_hijab("#7D5A9B", "#66477F"), motif=kancing),
    "kantor": dict(_D, baju="#4A5C8C", baju2="#3C4B75", celana="#2B3450", rambut=_hijab("#E58A7B", "#CB6F61"), motif=blazer),
    "rantang": dict(_D, baju="#F6E7C8", baju2="#DCC69B", celana="#3B3F52", rambut=_hijab("#E58A7B", "#CB6F61"), motif=rantang),
    "kambing": dict(_D, baju="#4A5C8C", baju2=_kaus.GELAP, celana="#2B3450", rambut=_hijab("#E58A7B", "#CB6F61"), motif=_kaus.di_badan(208, "#3C4B75")),
}
SUARA = {"piper": dict(nada=5, tempo=1.04), "gemini": dict(voice="Leda")}
