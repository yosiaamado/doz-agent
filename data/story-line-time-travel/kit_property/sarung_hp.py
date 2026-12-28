import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_daster", os.path.join(os.path.dirname(os.path.abspath(__file__)), "daster.py"))
_daster = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_daster)

OPSI = dict(tali="leher", hp=True, retak=False, baris=5, jumlah=0, polos="", panjang=200, jarak=[190, 262])


def kantong(c, tali="leher", hp=True, retak=False, panjang=200, polos=""):
    """One pouch, 108 wide and 160 high, the phone looking out of it. Origin: its centre."""
    if tali == "leher":  # round a neck
        for q in (-1, 1):
            line(c, [(q * 48, -66), (q * 58, -66 - panjang)], "#FFD84D", 9)
    elif tali == "gantung":  # one loop held in a hand
        line(c, [(-48, -66), (0, -66 - panjang), (48, -66)], "#FFD84D", 9)
    elif tali == "gulung":  # lying flat, the cord beside it
        c.new_path()
        c.move_to(-48, -62)
        c.curve_to(-66, -150, 70, -150, 48, -62)
        garis(c, "#FFD84D", 8)
    if hp:
        box(c, -42, -112, 84, 120, "#ECECF0", 14)
        box(c, -36, -92, 72, 90, "#4FA8D8", 3)
        box(c, -10, -104, 20, 5, "#9A9AA6", 2)
        if retak:
            line(c, [(36, -92), (8, -78), (-8, -86), (-20, -72)], "#23233A", 3)
            line(c, [(8, -78), (4, -60)], "#23233A", 3)
    rr(c, -54, -74, 108, 154, 20)
    c.save()
    c.clip()
    if polos:
        box(c, -58, -76, 116, 160, polos)
    else:
        _daster.kain(c, -58, -76, 58, 84)
    box(c, 34, -80, 30, 170, "#000000" if polos else _daster.GELAP, 0, .1 if polos else .35)
    c.restore()
    c.new_path()
    box(c, -58, -80, 116, 24, "#FFD84D", 10)
    for i in range(6):  # stitches
        line(c, [(-44 + i * 17, 66), (-36 + i * 17, 66)], "#FFF3DB", 3.5)


def gambar(c, t, o):
    n = o["jumlah"]
    if not n:
        return kantong(c, o["tali"], o["hp"], o["retak"], o["panjang"], o["polos"])
    k, (dx, dy) = int(o["baris"]), o["jarak"]  # laid out in rows, k in a row
    for i in range(math.ceil(n)):
        u = cl(n - i)
        c.save()
        c.translate((i % k - (k - 1) / 2) * dx, i // k * dy)
        c.scale(.4 + .6 * u, .4 + .6 * u)
        c.rotate((.05, -.04, .02, -.06, .03)[i * 3 % 5])
        box(c, -50, -62, 116, 154, "#000000", 22, .18)
        kantong(c, "gulung", False)
        c.restore()
