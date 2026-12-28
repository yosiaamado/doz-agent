import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_logo_stiker", os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.py"))
_logo = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_logo)

OPSI = dict(tumpuk=1, sisa="", nyala=0, warna="#3F7FBF", gelap="#2C5F96", dari=10)


def satu(c, warna="#3F7FBF", bayang=True):
    """One sticker, 200 x 230: white edge, wallet, SANGU."""
    if bayang:
        box(c, -96, -104, 200, 226, "#000000", 30, .16)
    box(c, -100, -112, 200, 226, "#FFFFFF", 30)
    box(c, -88, -100, 176, 202, warna, 22)
    c.save()
    c.translate(-4, -28)
    c.scale(.86, .86)
    _logo._tanda(c, "dompet", "#FFF9EC", warna)
    c.restore()
    text(c, "SANGU", 0, 78, 48, "#FFE08A")


def _papan(c, o):
    """The count that never leaves its corner: SISA n, and one small square for every sticker still in hand."""
    s = str(o["sisa"])
    c.scale(1 + .16 * o["nyala"], 1 + .16 * o["nyala"])
    box(c, -128, -88, 264, 208, "#000000", 28, .22)
    box(c, -132, -96, 264, 208, "#FFF9EC", 28)
    box(c, -124, -88, 248, 192, o["warna"], 22)
    text(c, "SISA", -52, 12, 46, "#FFF9EC")
    uk = min(118, 118 * 104 / lebar_teks(c, s, 118))
    text(c, s, 62, 12 + uk * .16, uk, "#FFD84D")
    n, d = int(float(s or 0)), int(o["dari"])
    for i in range(d):
        x, y = -96 + (i % 5) * 48, 48 + (i // 5) * 29
        box(c, x - 18, y - 11, 36, 22, "#FFD84D" if i < n else o["gelap"], 6)
    o["_catat"]("sisa stiker", -132, -96, 132, 112)


def gambar(c, t, o):
    if str(o["sisa"]) != "":
        return _papan(c, o)
    n = int(o["tumpuk"])
    for i in range(n - 1):  # a pile in the hand: the edges of the ones below
        d = (n - 1 - i)
        box(c, -100 + d * 5, -112 + d * 6, 200, 226, ("#DDE4EA", "#FFFFFF")[i % 2], 30)
    satu(c, o["warna"])
