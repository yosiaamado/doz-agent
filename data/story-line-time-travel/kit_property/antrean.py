import importlib.util
import os

from engine import rangka
from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_es_antre", os.path.join(os.path.dirname(os.path.abspath(__file__)), "es_kopi.py"))
_es = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_es)

OPSI = dict(jumlah=12, gelas=False, hp=False, tawa=False, mulai=0, sebaris=6, jarak=172, ukuran=.92)


def _pendek(c, b, h):
    c.new_path()
    c.arc(0, -14, 95, pi, 2 * pi)
    c.curve_to(66, -52, -40, -70, -95, -14)
    col(c, h)
    c.fill()


def _panjang(c, b, h):
    for q in (-1, 1):
        box(c, q * 92 - 21, -60, 42, 140, h, 20)
    _pendek(c, b, h)


def _hijab(c, b, h):
    c.new_path()
    c.arc(0, 0, 108, 0, 2 * pi)
    c.new_sub_path()
    c.arc_negative(0, 6, 78, 2 * pi, 0)
    col(c, h)
    c.fill()
    poly(c, [(-92, 60), (92, 60), (54, 128), (-54, 128)], h)


def _topi(c, b, h):
    _pendek(c, b, h)
    box(c, -100, -58, 200, 20, "#FFF3DB", 9)


def _cepol(c, b, h):
    el(c, 0, -118, 40, 36, h)
    _pendek(c, b, h)


# skin, shade, shirt, its shade, trousers, hair, colour of it
_ORANG = (("#D99A68", "#BC7D4E", "#6FA8D8", "#5789B5", "#3B3F52", _pendek, "#2A1B1E"),
          ("#E3A877", "#C98A5B", "#C79BB0", "#A97C93", "#4B4038", _hijab, "#7FB7A4"),
          ("#A9714A", "#8E5A38", "#F0B94F", "#D69E38", "#3E5077", _topi, "#C4515A"),
          ("#E0A878", "#C48A5A", "#FFF3DB", "#DCC69B", "#5A4668", _panjang, "#4A2C22"),
          ("#C88A5C", "#A66C42", "#57A96C", "#458A58", "#3A3F52", _pendek, "#1E1316"),
          ("#D8A47C", "#BA8560", "#D98C7A", "#B96F5E", "#33364C", _cepol, "#33201C"),
          ("#9A6542", "#7E4F31", "#E9E2D2", "#C9C0AC", "#2B3450", _topi, "#3F7FBF"))


def _orang(c, i, o, kiri):
    kulit, bayang, baju, baju2, celana, rambut, warna = _ORANG[i % len(_ORANG)]
    C = dict(kulit=kulit, bayang=bayang, baju=baju, baju2=baju2, celana=celana, T=206 - i % 3 * 6, w=78 + i % 4 * 3, kaki=190, dewasa=True,
             bulu_mata=rambut in (_panjang, _cepol, _hijab), rambut=lambda c, b: rambut(c, b, warna))
    t = o["_t"]
    if C["bulu_mata"]:  # `dewasa` gives long trousers but also a beard shadow: paint the face over it
        def muka(c, b):
            el(c, 0, 0, 94, 90, kulit)
            rambut(c, b, warna)
        C["rambut"] = muka
    p = rangka.pose_awal(C)
    p.update(napas=2 * sin(t * 2.6 + i), lirik=[(-.8 if kiri else .8) if i % 3 else 0, 0], kedip=1. if (t + i * .7) % 3.3 < .13 else 0.,
             mulut="senyum" if o["gelas"] or i % 2 else "datar", miring=.03 * sin(t * 1.3 + i))
    el(c, 0, 194, 92, 12, "#000000", .16)
    if o["gelas"]:
        p["tangan"] = [[-C["w"] - 14, 176], [54, 104]]
        rangka.tokoh(c, C, p)
        c.save()
        c.translate(50, 104 - C["T"] + 58)
        c.scale(.56, .56)
        _es.gambar(c, t, dict(_es.OPSI, _t=t, jari=kulit, bayang=bayang))
        c.restore()
    elif o["hp"]:  # a phone in one hand, the other one waves
        if o["tawa"]:
            p.update(mulut="tawa", mata="senang", napas=6 * abs(sin(t * 7 + i)))
        else:
            p["mulut"] = "senyum"
        p["tangan"] = [[-C["w"] - 26 - 20 * sin(t * 6 + i), 6], [62, 122]]
        x, y = c.device_to_user(*rangka.tokoh(c, C, p)["tangan_kanan"])
        c.save()
        c.translate(x, y - 34)
        c.scale(.56, .56)
        box(c, -58, -108, 116, 216, "#23233A", 24)
        el(c, -34, -86, 9, 9, "#6E6E7A")
        c.restore()
        el(c, x, y + 10, 22, 20, kulit)
    else:
        rangka.tokoh(c, C, p)


def gambar(c, t, o):
    """A queue: the first `sebaris` go right from the door along the pavement, the next row comes back on the road in front of them.
    Origin: the feet of the first one. Numbers in between fade the last one."""
    n = o["jumlah"]
    for i in range(int(o["mulai"]), int(math.ceil(n))):
        baris, k = divmod(i, int(o["sebaris"]))
        kiri = baris % 2 == 0
        s = o["ukuran"] * (1 + .2 * baris)
        x = (k + .25 * baris if kiri else o["sebaris"] - 1 - k + .5) * o["jarak"]
        y = baris * 225
        a = cl(n - i)
        c.save()
        c.translate(x, y - 196 * s + 14 * (1 - a))
        c.scale(s, s)
        if a < 1:
            c.push_group()
        _orang(c, i, o, kiri)
        if a < 1:
            c.pop_group_to_source()
            c.paint_with_alpha(a)
        c.restore()
