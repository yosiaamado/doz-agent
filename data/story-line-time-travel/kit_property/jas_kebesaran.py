import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_lengan_jas", os.path.join(os.path.dirname(os.path.abspath(__file__)), "lengan_panjang.py"))
_lengan = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_lengan)

OPSI = dict(tangan=[[-102, 179], [102, 179]], T=208, w=88, warna="#80664A", gelap="#64503A", kartu="", kartunya=1)


def gambar(c, t, o):
    """A suit jacket three sizes too big, over the character before it. Origin: his hip."""
    T, w, a, b = o["T"], o["w"], o["warna"], o["gelap"]
    c.translate(0, -T)
    for i, q in enumerate((-1, 1)):  # sleeves: longer than the arms, no hands to be seen
        S, E, H = _lengan.siku(T, w, q, *o["tangan"][i])
        r = math.atan2(H[1] - E[1], H[0] - E[0])
        X = (H[0] + 34 * cos(r), H[1] + 34 * sin(r))
        S = (q * w * 1.1, 44)
        line(c, [S, E, H], b, 74)
        c.save()
        c.translate(*X)
        c.rotate(r)
        box(c, -44, -41, 56, 82, b, 12)
        el(c, 12, 0, 11, 38, "#2E241B")
        c.restore()
    for q in (-1, 1):  # the two fronts, open over his own jacket
        c.new_path()
        c.move_to(q * 34, 2)
        c.curve_to(q * 92, 0, q * 134, 16, q * 138, 58)
        c.line_to(q * 142, T + 58)
        c.curve_to(q * 110, T + 72, q * 60, T + 72, q * 30, T + 62)
        c.line_to(q * 26, 150)
        c.close_path()
        col(c, a)
        c.fill()
        if q > 0:
            box(c, 106, 60, 36, T + 2, b, 8, .5)
        poly(c, [(q * 34, 2), (q * 72, 6), (q * 92, 74), (q * 64, 82), (q * 26, 156)], b)
        box(c, q * 88 - 34, T - 34, 68, 14, b, 5)
        el(c, q * 34, 186, 7, 7, "#3A2D20")
    if o["kartu"] and o["kartunya"] > 0:
        s, k = str(o["kartu"]).split("\n"), o["kartunya"]
        c.save()
        c.translate(0, 128)
        c.rotate(-.05)
        c.scale(k, k)
        box(c, -112, -44, 224, 96, "#000000", 10, .2)
        box(c, -112, -50, 224, 96, "#FFFDF6", 10)
        for i, x in enumerate(s):
            text(c, x, 0, -10 + i * 38 if len(s) > 1 else 10, min(38, 38 * 200 / lebar_teks(c, x, 38)), "#A8322C")
        c.restore()
