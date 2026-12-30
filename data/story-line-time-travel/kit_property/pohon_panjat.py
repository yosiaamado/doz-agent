import importlib.util
import os

from engine import rangka
from engine.gambar import *


def _muat(nama):
    s = importlib.util.spec_from_file_location("kit_pohon_" + nama, os.path.join(os.path.dirname(os.path.abspath(__file__)), nama + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_antre, _kaki = _muat("antrean"), _muat("kaki_gantung")
OPSI = dict(orang=3, mulai=0, warna="#57A96C", gelap="#458C58", ukuran=.62, kosong=-1)
# where somebody can sit: x on the branch, y of the branch
DUDUK = ((292, -422), (-214, -560), (-70, -800), (112, -686))


def _daun(c, titik, warna):
    for x, y, r in titik:
        el(c, x, y, r, r * .8, warna)


def _duduk(c, i, t):
    """Someone from the queue, now sitting, a phone held up in front of a laughing face."""
    kulit, bayang, baju, baju2, celana, rambut, warna = _antre._ORANG[i % len(_antre._ORANG)]

    def kepala(c, b):
        el(c, 0, 0, 94, 90, kulit)
        rambut(c, b, warna)
    C = dict(kulit=kulit, bayang=bayang, baju=baju, baju2=baju2, celana=celana, T=204, w=80, kaki=190, dewasa=True, rambut=kepala)
    p = rangka.pose_awal(C)
    p.update(napas=5 * abs(sin(t * 7 + i)), mata="senang", mulut="tawa", miring=.06 * sin(t * 3 + i), kaki=False,
             tangan=[[-96, 170], [168, 20]], lirik=[.7, -.1])
    titik = rangka.tokoh(c, C, p)
    x, y = c.device_to_user(*titik["tangan_kanan"])
    c.save()
    c.translate(x, y - 30)
    c.scale(.62, .62)
    box(c, -58, -108, 116, 216, "#23233A", 24)
    el(c, -34, -86, 9, 9, "#6E6E7A")
    c.restore()
    el(c, x, y + 14, 24, 22, kulit)
    _kaki.gambar(c, t, dict(_kaki.OPSI, _t=t + i, warna=celana, gelap=celana, w=80, sepatu="#3B2A2A"))


def gambar(c, t, o):
    """A big tree one can climb, with people filming themselves on its branches. Origin: the foot of the trunk; about 1150 high."""
    a, b = o["warna"], o["gelap"]
    el(c, 0, 4, 190, 20, "#000000", .16)
    _daun(c, ((-250, -760, 190), (240, -720, 200), (0, -960, 230), (-150, -900, 190), (170, -900, 200), (320, -600, 120), (-330, -640, 120)), b)
    kayu = "#7A4B34"
    poly(c, [(-66, 0), (66, 0), (42, -420), (34, -900), (-34, -900), (-46, -420)], kayu)
    for p, w in ((((20, -330), (120, -400), (350, -418)), 40), (((-20, -470), (-130, -530), (-350, -548)), 38), (((10, -640), (90, -680), (260, -690)), 30),
                 (((-6, -740), (-60, -782), (-190, -790)), 28)):
        line(c, p, kayu, w)
    line(c, [(26, -20), (18, -420)], "#5F3826", 14, .6)
    _daun(c, ((-60, -1010, 170), (110, -1000, 160), (-290, -850, 110), (300, -840, 120)), a)
    for i in range(int(o["orang"])):
        if i == o["kosong"]:
            continue
        x, y = DUDUK[i % 4]
        c.save()
        c.translate(x, y - 14)
        c.scale(o["ukuran"], o["ukuran"])
        _duduk(c, i + int(o["mulai"]), o["_t"] + i * .7)
        c.restore()
    _daun(c, ((408, -392, 50), (-372, -590, 64), (290, -740, 56), (-220, -830, 52)), a)
