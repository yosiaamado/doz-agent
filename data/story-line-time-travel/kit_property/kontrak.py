import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_suara_kontrak", os.path.join(os.path.dirname(os.path.abspath(__file__)), "papan_suara.py"))
_suara = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_suara)

OPSI = dict(judul="PERJANJIAN", jumlah="Rp5 MILIAR", tanda=0, nama="Arga", jari="", rebah=0)


def gambar(c, t, o):
    """The contract: amount, ten chairs (six and four), two signatures. Origin: its middle; 600 x 740."""
    c.scale(1, 1 - .8 * o["rebah"])
    box(c, -292, -360, 600, 740, "#000000", 10, .18)
    box(c, -300, -370, 600, 740, "#FFFDF6", 10)
    text(c, str(o["judul"]), 0, -286, 62, "#24304F")
    box(c, -240, -262, 480, 6, "#C9BFA8", 3)
    text(c, str(o["jumlah"]), 0, -180, 72, "#A8322C")
    for i in range(10):
        c.save()
        c.translate(-240 + i * 52 + (18 if i > 5 else 0) - 5, -58)
        c.scale(.2, .2)
        _suara.kursi(c, i < 6)
        c.restore()
    text(c, "PAK WIRA 6", -112, 36, 42, "#5A6072")
    text(c, "KAMI 4", 170, 36, 42, "#2E8453")
    for i in range(3):
        box(c, -240, 76 + i * 26, 480 - (i == 2) * 170, 9, "#DAD2C0", 4)
    for x, s in ((-140, "Pak Wira"), (150, str(o["nama"]))):
        line(c, [(x - 110, 270), (x + 110, 270)], "#8A8272", 4)
        text(c, s, x, 314, 34, "#5A6072")
    c.new_path()  # his is already there
    c.move_to(-226, 252)
    for a in ((-206, 190, -190, 200, -186, 250), (-176, 200, -160, 204, -156, 248), (-140, 214, -120, 220, -56, 228)):
        c.curve_to(*a)
    garis(c, "#24304F", 6)
    if o["tanda"] > 0:
        p = [(72, 254), (92, 196), (104, 186), (112, 250), (84, 228), (124, 226), (138, 244), (146, 220), (158, 246),
             (172, 218), (182, 262), (170, 286), (190, 232), (212, 224), (206, 246), (238, 230)]
        n = o["tanda"] * (len(p) - 1)
        i = int(n)
        q = p[:i + 1]
        if i < len(p) - 1:
            q = q + [(lerp(p[i][0], p[i + 1][0], n - i), lerp(p[i][1], p[i + 1][1], n - i))]
        line(c, q, "#2F5FA8", 7)
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 316, 120 + i * 34), (q * (264 - (i % 3 == 1) * 9), 114 + i * 34)], o["jari"], 32)
