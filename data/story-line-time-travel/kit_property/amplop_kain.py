import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_daster_amplop", os.path.join(os.path.dirname(os.path.abspath(__file__)), "daster.py"))
_daster = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_daster)

OPSI = dict(nama="", sisi="belakang", balik=0, buka=0, uang=0, jari="", sisi_jari="dua", bayang=True)


def _jahitan(c, titik, warna="#FFF3DB", w=5):
    """A row of stitches along the points."""
    for (x0, y0), (x1, y1) in zip(titik, titik[1:]):
        d = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(d / 22))
        for i in range(n):
            a, b = (i + .2) / n, (i + .75) / n
            line(c, [(lerp(x0, x1, a), lerp(y0, y1, a)), (lerp(x0, x1, b), lerp(y0, y1, b))], warna, w)


def _kain(c, bentuk, gelap=0):
    c.save()
    bentuk()
    c.clip()
    _daster.kain(c, -250, -330, 250, 180, 1.35)
    if gelap:
        c.rectangle(-300, -400, 600, 700)
        col(c, _daster.GELAP, gelap)
        c.fill()
    c.restore()
    c.new_path()


def _tutup(c, y):
    """The flap: its tip is at y, its foot on the upper edge."""
    c.new_path()
    c.move_to(-238, -152)
    c.line_to(238, -152)
    c.line_to(16, y)
    c.curve_to(6, y + (10 if y > -152 else -10), -6, y + (10 if y > -152 else -10), -16, y)
    c.close_path()


def gambar(c, t, o):
    """Pay envelope sewn from Ibu's daster. Origin: its middle; 480 x 320. Back: flap and button; front: a white patch for a name."""
    b = o["balik"]
    depan = (o["sisi"] == "depan") != (int(b + .5) % 2 == 1)
    c.save()
    c.scale(max(.03, abs(cos(pi * b))), 1)
    if o["bayang"]:
        box(c, -230, -146, 480, 322, "#000000", 16, .2)
    if o["buka"] > 0 and not depan:  # open: the flap stands up behind the money
        y = -152 - 130 * o["buka"]
        _kain(c, lambda: _tutup(c, y), .45)
        _tutup(c, y)
        garis(c, "#FFD84D", 7)
    if o["uang"] > 0:
        for i, (x, r, h) in enumerate(((-34, -.07, "#C4515A"), (30, .06, "#D9636B"), (-4, -.01, "#C4515A"))):
            c.save()
            c.translate(x, -70 - 118 * o["uang"] + i * 16)
            c.rotate(r)
            box(c, -166, -70, 332, 190, "#8E2F3B", 10)
            box(c, -162, -66, 324, 186, h, 9)
            box(c, -146, -50, 292, 160, "#FBE3DF", 6, .4)
            text(c, "100.000", 0, 6, 62, "#7E2430")
            c.restore()
    _kain(c, lambda: rr(c, -240, -160, 480, 320, 14))
    if o["uang"] > 0:
        box(c, -236, -160, 472, 12, "#3A2560", 6, .55)
    rr(c, -240, -160, 480, 320, 14)
    garis(c, _daster.GELAP, 5)
    _jahitan(c, [(-222, -142), (-222, 142), (222, 142), (222, -142)] + ([(-222, -142)] if depan else []))
    if depan:
        box(c, -150, -66, 308, 148, "#3A2560", 8, .3)
        box(c, -154, -72, 308, 148, "#FFFDF6", 8)
        _jahitan(c, [(-144, -62), (144, -62), (144, 66), (-144, 66), (-144, -62)], "#D9432F", 4)
        if str(o["nama"]):
            c.save()
            c.rotate(-.04)
            s = str(o["nama"])
            text(c, s, 0, 32, min(92, 92 * 250 / lebar_teks(c, s, 92)), "#2B3450")
            c.restore()
    elif o["buka"] <= 0:
        _kain(c, lambda: _tutup(c, 24), .32)
        _tutup(c, 24)
        garis(c, _daster.GELAP, 5)
        _jahitan(c, [(-206, -146), (0, 6), (206, -146)], "#FFD84D")
        el(c, 0, 22, 30, 30, "#3A2560", .35)
        el(c, 0, 18, 29, 29, "#FFD84D")
        el(c, 0, 18, 20, 20, "#F0B429")
        for x, y in ((-7, 11), (7, 11), (-7, 25), (7, 25)):
            el(c, x, y, 4, 4, "#7A4B34")
    c.restore()
    if o["jari"]:
        for q in {"dua": (-1, 1), "kiri": (-1,), "kanan": (1,)}[o["sisi_jari"]]:
            for i in range(4):
                w = 208 * max(.2, abs(cos(pi * o["balik"])))  # the fingers stay on the edge while it turns
                line(c, [(q * (w + 46), 6 + i * 30), (q * (w - (i % 3 == 1) * 8), 2 + i * 30)], o["jari"], 28)
