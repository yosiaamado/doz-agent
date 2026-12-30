import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_helm_ayam", os.path.join(os.path.dirname(os.path.abspath(__file__)), "helm.py"))
_helm = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_helm)

OPSI = dict(keranjang=True, lirik=0, angguk=1, kedip=0)


def ayam(c, o):
    """The passenger. Origin: where the body meets the basket's rim; about 220 wide, 300 high."""
    q = o["_t"]
    for a in (-.35, 0, .35):  # tail
        line(c, [(66, -36), (122, -86 + 52 * a)], "#C9542F", 22)
    el(c, 0, -34, 98, 80, "#F3EFE6")
    el(c, 34, -26, 52, 40, "#DDD5C4")
    for i in range(3):
        line(c, [(12 + i * 22, -10), (30 + i * 20, -2)], "#C4BAA5", 5)
    c.save()  # neck and head, with the small jerk of a chicken
    maju = o["angguk"] * 7 * (1 if sin(q * 3.3) > .82 else 0)
    c.translate(-26 - maju, -112)
    poly(c, [(-40, 10), (44, 6), (70, 80), (-52, 84)], "#F3EFE6")
    el(c, 0, -20, 58, 56, "#F3EFE6")
    x = 9 * o["lirik"]
    for k in (-1, 1):
        el(c, k * 25 + x, -14, 10, 1.5 if o["kedip"] else 12.5, TINTA)
        el(c, k * 25 + x + 3, -19, 3.5, 3.5, "#FFFFFF", 0 if o["kedip"] else 1)
    poly(c, [(-17 + x, 2), (17 + x, 2), (x, 27)], "#E8A92E")
    line(c, [(-13 + x, 9), (13 + x, 9)], "#B97F1E", 4)
    el(c, x - 6, 36, 9, 14, "#D9432F")
    el(c, x + 7, 36, 9, 14, "#D9432F")
    c.translate(0, -18)
    c.scale(.6, .6)
    _helm.cangkang(c, "#E8743B", "#C95A26", "GOJAG", "#FFFFFF")
    c.restore()


def gambar(c, t, o):
    ayam(c, o)
    if not o["keranjang"]:
        return
    poly(c, [(-128, -10), (128, -10), (104, 112), (-104, 112)], "#B9854A")
    for r in range(4):
        for i in range(9):
            if (r + i) % 2:
                box(c, -112 + i * 25 + r * 1.5, 10 + r * 25, 23, 22, "#D2A566", 4)
    box(c, -136, -20, 272, 26, "#8F6231", 12)
