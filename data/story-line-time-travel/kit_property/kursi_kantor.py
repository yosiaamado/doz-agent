import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_headphone", os.path.join(os.path.dirname(os.path.abspath(__file__)), "headphone.py"))
_hp = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_hp)
_a = importlib.util.spec_from_file_location("kit_ayam", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ayam_joget.py"))
_ayam = importlib.util.module_from_spec(_a)
_a.loader.exec_module(_ayam)
OPSI = dict(warna="#C4515A", gelap="#A53F49", headphone=False)


def gambar(c, t, o):
    """Dito's office chair, facing us. Origin: the middle of its seat, where a hip goes; the floor is 226 lower."""
    el(c, 0, 226, 140, 14, "#000000", .16)
    line(c, [(0, 20), (0, 176)], "#3A3F4E", 26)
    for x in (-112, -52, 52, 112):
        line(c, [(0, 176), (x, 206)], "#3A3F4E", 18)
        el(c, x, 214, 14, 12, "#23262F")
    line(c, [(0, -30), (0, 10)], "#3A3F4E", 40)
    box(c, -104, -292, 208, 262, o["gelap"], 56)
    box(c, -90, -280, 180, 236, o["warna"], 46)
    c.save()
    c.translate(0, -158)
    c.scale(.3, .3)
    _ayam.gambar(c, t, {**_ayam.OPSI, "_t": 0, "_isi": lambda c: None, "_catat": lambda *a: None})
    c.restore()
    for q in (-1, 1):
        line(c, [(q * 116, -76), (q * 118, 0)], "#3A3F4E", 16)
        line(c, [(q * 116, -84), (q * 118, -84)], "#23262F", 34)
    box(c, -112, -22, 224, 44, o["warna"], 20)
    box(c, -112, 4, 224, 20, o["gelap"], 10)
    if o["headphone"]:
        c.save()
        c.translate(0, -196)
        _hp.gambar(c, t, {**_hp.OPSI, "_t": 0, "leher": False})
        c.restore()
