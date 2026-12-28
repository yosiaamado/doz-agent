import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_daster", os.path.join(os.path.dirname(os.path.abspath(__file__)), "daster.py"))
_daster = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_daster)

OPSI = dict(jalan=0, kain=True, warna="#26283A")


def gambar(c, t, o):
    """An old black sewing machine from the side: needle left, wheel right. Origin: the middle of its foot."""
    a = o["_t"] * 9 * o["jalan"]
    h, e = o["warna"], "#F0B429"
    if o["kain"]:  # the cloth under the needle, hanging over the table's edge
        c.new_path()
        c.move_to(-250, -34)
        c.curve_to(-160, -48, -90, -30, -20, -34)
        c.line_to(-30, 120)
        c.curve_to(-90, 138, -170, 104, -244, 130)
        c.close_path()
        c.save()
        c.clip()
        _daster.kain(c, -260, -60, 0, 150)
        for x in (-196, -128, -70):
            line(c, [(x, 0), (x - 12, 150)], _daster.GELAP, 8, .45)
        c.restore()
        c.new_path()
    box(c, -200, -30, 400, 30, "#8E5836", 8)
    box(c, -190, -44, 380, 20, h, 8)
    line(c, [(-150, -96 + 9 * sin(a * 2)), (-150, -40)], "#B9BDC8", 6)
    box(c, -164, -104 + 9 * sin(a * 2), 28, 26, "#B9BDC8", 6)
    c.new_path()  # head, arm and pillar in one
    c.move_to(-184, -104)
    c.line_to(-184, -196)
    c.curve_to(-184, -224, -160, -232, -130, -228)
    c.curve_to(-40, -214, 40, -218, 128, -222)
    c.curve_to(166, -222, 172, -190, 166, -150)
    c.line_to(172, -40)
    c.line_to(64, -40)
    c.curve_to(82, -110, 60, -150, 10, -152)
    c.curve_to(-50, -154, -100, -150, -118, -132)
    c.line_to(-118, -104)
    c.close_path()
    col(c, h)
    c.fill()
    line(c, [(-100, -186), (110, -190)], e, 5)
    bunga = ((-60, -168), (20, -170), (120, -120))
    for x, y in bunga:
        for i in range(4):
            el(c, x + 8 * cos(i * pi / 2 + .78), y + 8 * sin(i * pi / 2 + .78), 5, 5, e)
    el(c, 188, -166, 18, 52, "#7B8296")
    el(c, 200, -166, 15, 50, "#B9BDC8")
    for i in range(3):
        y = -166 + 40 * sin(a + i * 2.1)
        el(c, 201, y, 6, 6, "#5B6275")
    box(c, -40, -256, 34, 34, "#7B57A8", 5)  # spool on top
    box(c, -46, -262, 46, 8, "#D9B98C", 3)
    line(c, [(-40, -240), (-150, -226), (-150, -104)], "#B79BE0", 3)
