import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_kambing", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kambing.py"))
_kambing = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_kambing)

OPSI = dict(warna="#FFC93C", gelap="#E5A91F", jari="")
WARNA, GELAP = OPSI["warna"], OPSI["gelap"]


def cetak(c, x, y, k):
    """The print: the goat's face in a white disc, readable however the wearer is turned."""
    c.save()
    c.translate(x, y)
    c.scale(k * (-1 if c.get_matrix().xx < 0 else 1), k)
    el(c, 0, 2, 122, 122, "#FFF9EC")
    c.translate(0, 14)
    c.scale(.86, .86)
    _kambing.muka(c)
    c.restore()


def di_badan(tinggi=0, bawah=""):
    """Chest drawing for a character file; `tinggi`: where the shirt ends on someone in a long tunic."""
    def motif(c, belakang):
        if tinggi:
            box(c, -160, 0, 320, tinggi, WARNA)
            box(c, -160, tinggi - 7, 320, 7, GELAP)
        c.new_path()
        c.arc(0, -4, 44, .1, pi - .1)
        garis(c, GELAP, 12)
        if not belakang:
            cetak(c, 0, 116, .56)
        if tinggi:  # the rig's side shade is shirt-coloured: the tunic below gets its own
            if bawah:
                box(c, 46, tinggi, 200, 200, bawah, 0, .45)
            c.rectangle(-200, -80, 400, 80 + tinggi)
            c.clip()
    return motif


def gambar(c, t, o):
    """A T-shirt held up by its shoulders. Origin: the middle of the chest; 360 x 330."""
    a, b = o["warna"], o["gelap"]
    for q in (-1, 1):
        poly(c, [(q * 84, -150), (q * 180, -84), (q * 138, -22), (q * 84, -62)], b)
    c.new_path()
    c.move_to(-94, -158)
    c.curve_to(-50, -126, 50, -126, 94, -158)
    c.line_to(108, 164)
    c.curve_to(40, 174, -40, 174, -108, 164)
    c.close_path()
    col(c, a)
    c.fill()
    cetak(c, 0, 6, .74)
    if o["jari"]:
        for q in (-1, 1):
            for i in range(3):
                line(c, [(q * (92 + i * 22), -160 + i * 14), (q * (86 + i * 22), -126 + i * 14)], o["jari"], 22)
