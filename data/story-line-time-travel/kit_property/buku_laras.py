import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_struk_buku", os.path.join(os.path.dirname(os.path.abspath(__file__)), "struk_laras.py"))
_struk = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_struk)

OPSI = dict(balik=0, coret=1, tutup=False, jari="", lengan="")
BIRU, W, H = "#3F5E8C", 330, 460


def _garis(c, x):
    for i in range(12):
        line(c, [(x + 18, -170 + i * 34), (x + W - 18, -170 + i * 34)], "#D5DFEA", 3)


def _kedai(c):
    """Left page: her stall, by hand."""
    X = -W / 2
    p = lambda *q: [(X + a, b) for a, b in q]
    text(c, "KEDAI LARAS", X, -166, 42, BIRU)
    line(c, p((-118, -150), (-20, -154), (118, -149)), BIRU, 6)
    for i in range(6):  # awning
        c.new_path()
        c.arc(X - 105 + i * 42, -76, 21, 0, pi)
        garis(c, BIRU, 6)
        line(c, p((-126 + i * 42, -78), (-112 + i * 38, -122)), BIRU, 5)
    line(c, p((-112, -122), (112, -124)), BIRU, 7)
    line(c, p((-126, -78), (126, -78)), BIRU, 6)
    line(c, p((-112, -56), (-112, 128)), BIRU, 7)
    line(c, p((112, -56), (113, 128)), BIRU, 7)
    line(c, p((-120, 40), (120, 38)), BIRU, 8)
    line(c, p((-112, 128), (113, 129)), BIRU, 7)
    for x in (-64, 0, 60):  # cups on the counter
        line(c, p((x - 14, 4), (x - 10, 36), (x + 12, 36), (x + 16, 4), (x - 14, 4)), BIRU, 5)
        line(c, p((x + 2, 4), (x + 8, -22)), BIRU, 5)
    c.new_path()  # someone behind it, smiling
    c.arc(X, -24, 0.1, 0, .1)
    c.new_path()
    c.arc(X, 84, 26, .3, pi - .3)
    garis(c, BIRU, 6)
    el(c, X - 14, 74, 4, 4, BIRU)
    el(c, X + 14, 74, 4, 4, BIRU)
    for q in (-1, 1):  # stools
        line(c, p((q * 60, 172), (q * 60 - 14, 204)), BIRU, 5)
        line(c, p((q * 60 - 22, 172), (q * 60 + 22, 172)), BIRU, 7)
        line(c, p((q * 60, 172), (q * 60 + 14, 204)), BIRU, 5)


def _resep(c):
    """Right page: the recipe, and the month she wanted to open."""
    X = 26
    text(c, "ES KOPI SUSU", X, -166, 38, BIRU, rata="l")
    for i, s in enumerate(("- kopi", "- susu", "- gula merah,", "  dilelehkan", "- es batu")):
        text(c, s, X, -112 + i * 44, 34, BIRU, rata="l")
    c.save()
    c.translate(W / 2 - 8, 146)
    c.rotate(-.05)
    text(c, "BUKA", 0, -8, 50, "#D9432F")
    text(c, "MARET 2017", 0, 42, 43, "#D9432F")
    rr(c, -138, -58, 276, 118, 34)
    garis(c, "#D9432F", 6)
    c.restore()


def _depan(c, coret):
    """The first page: the idea of episode 5, crossed out."""
    c.save()
    c.translate(W / 2, 40)
    c.rectangle(-W / 2, -204, W, 394)
    c.clip()
    c.scale(.86, .86)
    _struk._isi(c, dict(nama=1, gambar=1))
    c.restore()
    for i, p in enumerate((((26, -190), (304, 196)), ((300, -196), (30, 200)))):
        u = cl(coret * 2 - i)
        if u > 0:
            (x0, y0), (x1, y1) = p
            line(c, [(x0, y0), (lerp(x0, x1, u * .5) + 6, lerp(y0, y1, u * .5)), (lerp(x0, x1, u), lerp(y0, y1, u))], "#D9432F", 15)


def _halaman(c, sisi, isi):
    x = 0 if sisi > 0 else -W
    box(c, x, -H / 2, W, H, "#FFF6DF", 8)
    box(c, x if sisi > 0 else -26, -H / 2, 26, H, "#000000", 0, .06)
    _garis(c, x)
    isi(c)


def gambar(c, t, o):
    """Laras's old exercise book, open: 660 x 460, origin at its middle. `balik` 0: her stall and the recipe; 1: turned back to the first page."""
    if o["tutup"]:
        box(c, -160, -222, 330, 460, "#000000", 14, .16)
        box(c, -W / 2, -H / 2, W, H, "#2F6F8F", 14)
        box(c, -W / 2, -H / 2, 40, H, "#24566F", 14)
        box(c, -88, -130, 210, 110, "#FFF6DF", 8)
        text(c, "LARAS", 17, -58, 52, BIRU)
        return
    box(c, -W - 14, -H / 2 - 4, 2 * W + 36, H + 30, "#000000", 14, .18)
    box(c, -W - 14, -H / 2 - 12, 2 * W + 28, H + 24, "#2F6F8F", 14)
    u = cl(o["balik"])
    sampul = lambda c: text(c, "LARAS", -W / 2, 10, 46, "#B9C6D6")
    # the leaf in the air goes from the left side over to the right one
    _halaman(c, -1, _kedai if u <= 0 else sampul)
    _halaman(c, 1, _resep if u < 1 else lambda c: _depan(c, o["coret"]))
    if 0 < u < 1:
        k = cos(pi * u)
        c.save()
        c.scale(abs(k), 1 + .05 * sin(pi * u))
        _halaman(c, -1 if k > 0 else 1, _kedai if k > 0 else lambda c: _depan(c, 0))
        c.restore()
    line(c, [(0, -H / 2), (0, H / 2)], "#D8C9A4", 5)
    if o["jari"]:
        for q in (-1, 1):
            if o["lengan"]:
                line(c, [(q * (W + 58), 180), (q * (W + 130), 560)], o["jari"], 84)
                line(c, [(q * (W + 100), 420), (q * (W + 190), 900)], o["lengan"], 130)
            el(c, q * (W + 34), 130, 54, 70, o["jari"])
            for i in range(4):
                line(c, [(q * (W + 28), 76 + i * 36), (q * (W + 2 - (i % 3 == 1) * 8), 70 + i * 36)], o["jari"], 32)
