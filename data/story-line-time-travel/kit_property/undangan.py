import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_pelaminan", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_latar", "pelaminan.py"))
_p = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_p)
OPSI = dict(nama="RIAN", waktu="MINGGU, 8 JULI", jam="20.00", lingkar=0, jari="")


def gambar(c, t, o):
    """Wedding invitation. Origin: its middle; 520 x 700."""
    box(c, -252, -340, 520, 700, "#000000", 16, .2)
    box(c, -260, -350, 520, 700, "#F6E7C4", 16)
    rr(c, -238, -328, 476, 656, 12)
    c.set_line_width(7)
    col(c, "#C98F2B")
    c.stroke()
    for x, y, b in ((-190, -290, 2), (190, -290, 5), (-190, 290, 9), (190, 290, 4)):
        _p.bunga(c, x, y, .95, 10, b)
    text(c, "NIKAHAN", 0, -168, 64, "#7A2B3C")
    text(c, str(o["nama"]), 0, -34, min(136, 136 * 400 / lebar_teks(c, str(o["nama"]), 136)), "#B98A35")
    text(c, str(o["waktu"]), 0, 74, min(54, 54 * 420 / lebar_teks(c, str(o["waktu"]), 54)), "#7A2B3C")
    text(c, str(o["jam"]), 0, 172, 92, "#7A2B3C")
    if o["lingkar"] > 0:
        c.save()
        c.translate(0, 120)
        c.scale(1, .58)
        c.new_path()
        c.arc(0, 0, 246, -2.4, -2.4 + 2 * pi * 1.03 * o["lingkar"])
        c.restore()
        garis(c, "#D9432F", 12)
    if o["jari"]:
        for i in range(4):
            line(c, [(292, 60 + i * 44), (238, 54 + i * 44)], o["jari"], 42)
