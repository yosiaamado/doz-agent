import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_tangan_jahit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "tangan.py"))
_tangan = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_tangan)

OPSI = dict(jalan=1, dekat=False, tangan=True, kulit="#E3A877", bayang="#C98A5B", lengan="#BC6480", kain="#8FC7D8", gelap="#6BA6BA")


def _kancing(c, x, y, r):
    el(c, x + 3, y + 5, r, r, "#000000", .2)
    el(c, x, y, r, r, "#D9432F")
    el(c, x, y, r * .72, r * .72, "#B8342A")
    for a in (-1, 1):
        for b in (-1, 1):
            el(c, x + a * r * .24, y + b * r * .24, r * .11, r * .11, "#FFF3DB")


def gambar(c, t, o):
    """Sewing a button on by hand. `dekat`: 1080 wide, origin the button; otherwise the shirt in her lap, 230 wide."""
    k, b, a = o["kulit"], o["bayang"], o["kain"]
    u = .5 + .5 * sin(o["_t"] * 3.4) if o["jalan"] else 0
    if not o["dekat"]:
        c.new_path()
        c.move_to(-112, -44)
        c.curve_to(-60, -66, 60, -66, 112, -40)
        c.curve_to(136, 20, 120, 74, 92, 92)
        c.curve_to(30, 72, -30, 110, -96, 84)
        c.curve_to(-126, 50, -130, 0, -112, -44)
        c.close_path()
        col(c, a)
        c.fill()
        line(c, [(-4, -52), (8, 84)], o["gelap"], 6)
        for y in (-26, 52):
            _kancing(c, 4, y, 9)
        _kancing(c, 6, 14, 13)
        if not o["tangan"]:  # put down for a moment: the needle stays in the cloth
            line(c, [(6, 14), (58, -12)], "#E9EDF5", 5)
            return
        x, y = 62 + 14 * u, -26 - 40 * u
        line(c, [(10, 14), (x - 16, y + 18)], "#FFF3DB", 3)
        line(c, [(x - 22, y + 24), (x, y)], "#E9EDF5", 5)
        for i in range(3):  # left hand holds the cloth
            line(c, [(-92, 14 + i * 17), (-50 + i * 2, 12 + i * 17)], b, 21)
            line(c, [(-92, 14 + i * 17), (-50 + i * 2, 12 + i * 17)], k, 18)
        box(c, -74, 3, 15, 20, "#FFF3DB", 4)
        el(c, -100, 30, 26, 30, k)
        el(c, x + 34, y + 10, 26, 25, k)  # right hand with the needle
        for i in range(2):
            line(c, [(x + 30, y - 6 + i * 18), (x + 2, y - 3 + i * 9)], b, 19)
            line(c, [(x + 30, y - 6 + i * 18), (x + 2, y - 3 + i * 9)], k, 16)
        return
    c.new_path()  # the cloth, filling the lower part of the frame
    c.move_to(-900, -230)
    c.curve_to(-500, -330, -200, -250, 40, -300)
    c.curve_to(330, -350, 600, -250, 900, -290)
    c.line_to(900, 1400)
    c.line_to(-900, 1400)
    c.close_path()
    col(c, a)
    c.fill()
    for p in ([(-640, -200), (-420, 1300)], [(560, -210), (430, 1300)]):
        line(c, p, o["gelap"], 26, .5)
    line(c, [(-84, -286), (-64, 1300)], o["gelap"], 9)
    line(c, [(108, -300), (128, 1300)], o["gelap"], 9)
    _kancing(c, 14, 470, 62)
    for q in (-1, 1):
        line(c, [(q * 12 + 14, 470 - 14), (q * 12 + 14, 470 + 14)], "#FFF3DB", 7)
    _kancing(c, 0, 0, 74)
    line(c, [(-17, -17), (17, 17)], "#FFF3DB", 9)
    x, y = 150 + 70 * u, -90 - 150 * u  # tip of thumb and index on the needle
    c.new_path()  # the thread from the button to the needle's eye
    c.move_to(17, -17)
    c.curve_to(60, -20 - 60 * u, 60, -140, x + 20, y - 40)
    garis(c, "#FFF3DB", 6)
    line(c, [(x - 104, y + 72), (x + 24, y - 18)], "#7B8296", 11)
    line(c, [(x - 104, y + 72), (x + 24, y - 18)], "#F4F8FF", 7)
    c.save()  # right hand, from the lower right
    c.translate(x, y)
    c.scale(1.35, 1.35)
    _tangan.cubit(c, dict(_tangan.OPSI, kulit=k, bayang=b))
    c.restore()
    c.save()  # left hand holds the cloth, from the lower left, a plaster on its index finger
    c.translate(-150, 130)
    line(c, [(-640, 470), (-250, 160)], k, 170)
    for y0, xt, yt in ((190, -30, 176), (124, 6, 104), (52, 18, 36), (-20, -4, -34)):
        _tangan._jari(c, [(-230, y0 + 24), (-110, y0), (xt, yt)], 66, k, b)
    c.new_path()
    c.arc(-250, 120, 132, 0, 2 * pi)
    col(c, k)
    c.fill()
    _tangan._jari(c, [(-300, 20), (-230, -110), (-150, -150)], 70, k, b)
    line(c, [(-300, 50), (-262, -40)], k, 72)
    c.save()  # the plaster
    c.translate(-62, -28)
    c.rotate(-.08)
    box(c, -46, -40, 92, 80, "#D9B98C", 14)
    box(c, -42, -37, 84, 74, "#FFF3DB", 12)
    box(c, -20, -37, 40, 74, "#F0D9B5", 4)
    for i in (-1, 1):
        for j in range(3):
            el(c, i * 31, -20 + j * 20, 3.5, 3.5, "#C98A5B")
    c.restore()
    c.restore()
