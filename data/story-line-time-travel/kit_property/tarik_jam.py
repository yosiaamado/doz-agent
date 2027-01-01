import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_arloji_tarik", os.path.join(os.path.dirname(os.path.abspath(__file__)), "arloji.py"))
_arloji = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_arloji)

OPSI = dict(lepas=0, geser=0, kulit="#C88A5C", bayang="#A66C42", lengan="#F6E7C8", kulit2="#D99A68", bayang2="#BC7D4E", lengan2="#CF901C",
            manset2="#FFF3DB", jam="20.05", putaran=0, detik=-1)


def _tangan(c, k, b, lengan, manset, lepas):
    """A hand that comes in from the left and holds the strap, four fingers over it. `lepas`: 0 to 4 fingers have let go."""
    box(c, -1200, -96, 700, 192, lengan, 30)
    if manset:
        box(c, -530, -104, 62, 208, manset, 16)
    line(c, [(-520 if manset else -540, 0), (-330, 0)], k, 124)
    el(c, -318, 0, 92, 100, k)
    line(c, [(-330, 62), (-206, 86)], b, 46)  # the thumb, under the strap
    for i in range(4):
        u = cl(lepas - i)
        y = -66 + i * 44
        ujung = (lerp(-196, -262, u), lerp(y + 10, y - 66 - i * 6, u))
        line(c, [(-318, y), (lerp(-236, -288, u), lerp(y - 8, y - 34, u)), ujung], b, 46)
        line(c, [(-318, y), (lerp(-236, -288, u), lerp(y - 8, y - 34, u)), ujung], k, 39)


def gambar(c, t, o):
    """Two people pull at the gold watch: her hand from the left, his from the right. Origin: the watch; about 1100 wide."""
    c.save()
    c.translate(o["geser"], 0)
    for q in (-1, 1):  # the strap, lying flat from hand to hand
        box(c, -330 if q < 0 else 60, -38, 270, 76, "#7A4B34", 12)
        box(c, -330 if q < 0 else 60, 20, 270, 18, "#5A3525", 8)
    c.save()
    c.scale(.95, .95)
    _arloji.gambar(c, t, {**_arloji.OPSI, "tali": False, "gores": True, "tahun": "", "jam": o["jam"], "putaran": o["putaran"], "detik": o["detik"], "_t": t})
    c.restore()
    _tangan(c, o["kulit"], o["bayang"], o["lengan"], "", 0)
    c.save()
    c.translate(o["lepas"] * 16, 0)
    c.scale(-1, 1)
    _tangan(c, o["kulit2"], o["bayang2"], o["lengan2"], o["manset2"], o["lepas"])
    c.restore()
    c.restore()
