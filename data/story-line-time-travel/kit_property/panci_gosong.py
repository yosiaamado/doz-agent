import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_dapur", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pintu_dapur.py"))
_dapur = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_dapur)

OPSI = dict(asap=1, jari="")


def gambar(c, t, o):
    """A pot of burnt rice with its lid off. Origin: its middle; 260 wide with handles, 150 high."""
    _dapur.kepul(c, o["_t"], 0, -84, o["asap"], "#3B363E", .8, 230, 1.15)
    for q in (-1, 1):
        rr(c, q * 118 - 26, -34, 52, 30, 14)
        garis(c, "#6E7484", 12)
    el(c, 0, -62, 106, 30, "#6E7484")
    el(c, 0, -62, 95, 23, "#17141A")
    for i in range(9):
        el(c, -66 + i * 16.5, -66 + 6 * sin(i * 2.1), 14, 9, "#2E2727" if i % 2 else "#403233")
    c.new_path()
    c.move_to(-106, -60)
    c.curve_to(-100, -28, 100, -28, 106, -60)
    c.line_to(98, 58)
    c.curve_to(90, 84, -90, 84, -98, 58)
    c.close_path()
    col(c, "#8C93A4")
    c.fill_preserve()
    c.save()
    c.clip()
    el(c, 0, 92, 130, 62, "#1D1A20")
    el(c, 70, 30, 44, 42, "#1D1A20", .8)
    box(c, -84, -30, 16, 70, "#FFFFFF", 8, .35)
    c.restore()
    if o["jari"]:
        for q in (-1, 1):
            for i in range(3):
                line(c, [(q * 142, -26 + i * 17), (q * 114, -28 + i * 17)], o["jari"], 18)
