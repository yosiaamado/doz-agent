import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_kain_sisa", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kain_daster.py"))
_kain = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_kain)

OPSI = dict(lebar=808, warna="#7B57A8")


def _benang(c, p, warna, w=5):
    c.new_path()
    c.move_to(*p[0])
    for i in range(1, len(p) - 2, 3):
        c.curve_to(*p[i], *p[i + 1], *p[i + 2])
    garis(c, warna, w)


def gambar(c, t, o):
    """What a sewing table leaves behind: a paler wall, a clean patch of floor, four dents, loose thread.
    Origin: the floor in the middle between its front legs (`lebar` apart); the wall is 320 higher."""
    w = o["lebar"] / 2
    box(c, -w - 20, -606, 2 * w + 40, 284, "#B9DCCB", 4, .5)  # wainscot that saw no sun
    c.new_path()
    c.move_to(-w + 60, -300)
    c.line_to(w - 60, -300)
    c.line_to(w + 24, 26)
    c.line_to(-w - 24, 26)
    c.close_path()
    col(c, "#E9A07E", .75)
    c.fill()
    for q in (-1, 1):  # dents of the legs
        for x, y, r in ((q * w, 0, 34), (q * (w - 74), -278, 24)):
            line(c, [(x - r * 1.5, y + 7), (x - r * .4, y + 11), (x + r * 1.7, y + 6)], "#A85F42", 7, .8)
            box(c, x - r * .95, y - r * .36, r * 1.9, r * .72, "#8A4630", 7)
            box(c, x - r * .72, y - r * .2, r * 1.44, r * .42, "#A3573D", 5)
    v = o["warna"]
    _benang(c, [(-190, -120), (-120, -200), (-60, -60), (-10, -130), (30, -190), (90, -150), (60, -96)], v, 7)
    _benang(c, [(60, -96), (20, -40), (170, -30), (230, -90)], v, 7)
    _benang(c, [(-250, -30), (-220, -70), (-170, -10), (-130, -44)], "#FFD84D", 6)
    c.save()  # an empty spool on its side
    c.translate(262, -96)
    c.rotate(-.3)
    el(c, 0, 26, 56, 8, "#000000", .18)
    box(c, -40, -18, 80, 40, "#D9B98C", 4)
    line(c, [(-20, -14), (-20, 18)], v, 8)
    line(c, [(2, -14), (2, 18)], v, 8)
    for x in (-46, 40):
        box(c, x, -30, 14, 62, "#B98F5C", 6)
    c.restore()
    c.save()
    c.translate(-292, -148)
    c.rotate(.2)
    _kain.gambar(c, 0, dict(_kain.OPSI, guntingan=True))
    c.restore()
