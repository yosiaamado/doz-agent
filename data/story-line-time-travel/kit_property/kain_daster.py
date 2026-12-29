import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_daster_kain", os.path.join(os.path.dirname(os.path.abspath(__file__)), "daster.py"))
_daster = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_daster)

OPSI = dict(jalan=0, lebar=420, panjang=250, guntingan=False)


def _bentuk(c, w, p, g):
    c.new_path()
    c.move_to(-w * .56, 6)
    c.curve_to(-w * .5, -64, -w * .2, -40, -w * .02, -26)
    c.curve_to(w * .16, -14, w * .3, -52, w * .44, -6)
    c.line_to(w * .5 + g, p * .8)
    c.curve_to(w * .3, p * .98, w * .16, p * .74, w * .02 + g, p)
    c.curve_to(-w * .16, p * 1.1, -w * .3, p * .8, -w * .54 + g, p * .96)
    c.close_path()


def gambar(c, t, o):
    """The daster while she sews it: heaped on the table, hanging over its front edge. Origin: the edge, in the middle."""
    if o["guntingan"]:  # a scrap on the floor
        p = [(-58, -10), (-20, -26), (46, -18), (60, 10), (8, 24), (-40, 18)]
        poly(c, [(x + 6, y + 8) for x, y in p], "#000000", .18)
        c.save()
        c.new_path()
        for q in p:
            c.line_to(*q)
        c.close_path()
        c.clip()
        _daster.kain(c, -70, -40, 70, 40, .8)
        c.restore()
        c.new_path()
        return
    w, p = o["lebar"], o["panjang"]
    g = 5 * sin(o["_t"] * 18) * o["jalan"]
    _bentuk(c, w, p, g)
    c.save()
    c.translate(8, 10)
    col(c, "#000000", .16)
    c.restore()
    c.save()
    c.clip()
    _daster.kain(c, -w * .62 + g, -70, w * .62 + g, p * 1.15, 1.5)
    for x in (-.4, -.16, .1, .3):
        line(c, [(x * w, 10), (x * w * 1.08 + g, p * 1.1)], _daster.GELAP, 11, .42)
    box(c, -w * .7, 2, w * 1.4, 12, _daster.GELAP, 0, .3)  # where it bends over the edge
    c.restore()
    c.new_path()  # the hem
    c.move_to(w * .5 + g, p * .8)
    c.curve_to(w * .3, p * .98, w * .16, p * .74, w * .02 + g, p)
    c.curve_to(-w * .16, p * 1.1, -w * .3, p * .8, -w * .54 + g, p * .96)
    garis(c, "#FFD84D", 9)
