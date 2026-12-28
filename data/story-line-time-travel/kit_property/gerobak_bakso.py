import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_utang", os.path.join(os.path.dirname(os.path.abspath(__file__)), "daftar_utang.py"))
_utang = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_utang)

OPSI = dict(utang=True, uap=1)


def gambar(c, t, o):
    """Blue wooden cart: BAKSO on its front, a glass case on the right, the pot on the left. Origin: the ground
    between its wheels; 640 wide. Its top edge is 340 above the ground, whoever sells stands behind it at x -100."""
    el(c, 0, 4, 330, 20, "#000000", .16)
    for x in (-200, 200):
        el(c, x, -52, 56, 56, "#2B2B36")
        el(c, x, -52, 40, 40, "#B9B6BC")
        for i in range(4):
            a = i * pi / 4
            line(c, [(x - 40 * cos(a), -52 - 40 * sin(a)), (x + 40 * cos(a), -52 + 40 * sin(a))], "#6E6E7A", 5)
        el(c, x, -52, 11, 11, "#2B2B36")
    # the glass case
    box(c, 40, -640, 260, 310, "#8E5836", 8)
    box(c, 54, -606, 232, 262, "#D8EEF2", 4)
    box(c, 54, -486, 232, 10, "#8E5836")
    for i in range(5):
        el(c, 82 + i * 44, -506, 21, 20, "#B98A6A")
        el(c, 76 + i * 44, -513, 6, 5, "#FFFFFF", .5)
    for i in range(3):  # noodles
        el(c, 100 + i * 70, -372, 34, 26, "#F6D77A")
        for q in (-1, 1):
            line(c, [(80 + i * 70, -372 + q * 7), (120 + i * 70, -374 + q * 9)], "#D6AC3E", 3)
    box(c, 28, -668, 284, 36, "#D9432F", 10)
    # the pot on the left
    box(c, -286, -424, 124, 92, "#B9BDC8", 10)
    box(c, -296, -434, 144, 20, "#8A93A5", 9)
    if o["uap"]:
        for i in range(3):
            u = (o["_t"] * .5 + i / 3) % 1
            el(c, -224 + 16 * sin(u * 6 + i * 2), -450 - u * 110, 18 + 16 * u, 16 + 14 * u, "#FFFFFF", .5 * (1 - u) * o["uap"])
    box(c, -320, -350, 640, 34, "#8E5836", 10)  # its top
    box(c, -304, -318, 608, 224, "#3F7FBF", 10)
    box(c, -304, -120, 608, 26, "#2C5F96", 8)
    box(c, -280, -298, 330, 96, "#FFF3DB", 12)
    text(c, "BAKSO", -115, -222, 88, "#D9432F")
    box(c, -334, -300, 40, 20, "#8E5836", 8)
    if o["utang"]:
        c.save()
        c.translate(180, -596)
        c.scale(.56, .56)
        _utang.gambar(c, t, dict(_utang.OPSI, turun=1))
        c.restore()
