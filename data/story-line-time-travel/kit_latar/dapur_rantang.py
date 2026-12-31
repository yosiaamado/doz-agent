import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_rantang_latar", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "rantang.py"))
_rantang = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_rantang)

OPSI = dict(papan="RANTANG")


def _rak(c, x0, x1, y, n):
    box(c, x0, y, x1 - x0, 24, "#A9714A", 6)
    box(c, x0, y + 16, x1 - x0, 8, "#7A4B34", 4)
    for i in range(n):
        c.save()
        c.translate(x0 + (i + .5) * (x1 - x0) / n, y)
        c.scale(.46, .46)
        _rantang.gambar(c, 0, _rantang.OPSI)
        c.restore()


def lapis(o):
    def dinding(c):
        box(c, -700, -800, 3400, 1700, "#F7DFA6")
        for i in range(27):  # tiles above the counter
            for k in range(3):
                box(c, -640 + i * 120, 520 + k * 120, 112, 112, "#FFF6DF", 6)
        box(c, -700, 868, 3400, 1300, "#C98A6A")
        for i in range(24):
            line(c, [(-900 + i * 170, 2100), (-300 + i * 105, 868)], "#B5765A", 5)
        for y in (960, 1090, 1270, 1500):
            line(c, [(-700, y), (2700, y)], "#B5765A", 5)
        _rak(c, 380, 1540, 286, 11)
        _rak(c, 380, 1540, 462, 11)
        if o["papan"]:
            w = 620
            for x in (690, 1230):
                line(c, [(x, -620), (x, -6)], "#7A4B34", 8)
            box(c, 960 - w / 2, -24, w, 126, "#23655F", 26)
            box(c, 960 - w / 2 + 12, -14, w - 24, 106, "#2F8078", 20)
            text(c, str(o["papan"]), 960, 72, 92, "#FFF3DB")
        for x in (420, 1500):  # lamps
            line(c, [(x, -500), (x, -40)], "#7A4B34", 6)
            poly(c, [(x - 62, 20), (x - 26, -44), (x + 26, -44), (x + 62, 20)], "#E8743B")
            glow(c, x, 40, 210, "#FFF3C4", .5)

    def meja(c):  # the counter on the left: whoever has `lapis: 1` stands behind it
        el(c, 120, 1176, 720, 20, "#000000", .15)
        box(c, -700, 846, 1480, 326, "#E8D2A0")
        for i in range(12):
            box(c, -690 + i * 122, 890, 110, 262, "#DDC38B", 8)
        box(c, -700, 820, 1500, 42, "#8E5A38", 12)
        box(c, -700, 850, 1500, 12, "#74401F", 6)

    return [dict(gambar=dinding), dict(gambar=meja)]
