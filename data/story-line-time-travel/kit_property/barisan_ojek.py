import importlib.util
import os

from engine.gambar import *

_DIR = os.path.dirname(os.path.abspath(__file__))


def _muat(nama):
    s = importlib.util.spec_from_file_location("kit_bo_" + nama, os.path.join(_DIR, nama + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_foto, _kardus = _muat("foto_keluarga"), _muat("kardus_masker")
OPSI = dict(jumlah=20, lambai=1, kardus=True)
_EKSPRESI = ("senang", "senyum", "tawa", "senyum")
_KULIT = (("#9A6542", "#7E4F31"), ("#C98A5B", "#AC7146"), ("#7E5236", "#653F28"), ("#B47A50", "#95603C"))


def gambar(c, t, o):
    """Twenty GOJAG drivers in four rows, two cartons each, waving. Origin: the feet of the front row's middle."""
    q, n = o["_t"], 0
    for b, (y, k, jarak) in enumerate(((-168, .62, 148), (-116, .7, 162), (-58, .79, 180), (0, .89, 200))):
        for i in range(5):
            n += 1
            if n > o["jumlah"]:
                return
            x = (i - 2) * jarak + (b % 2 - .5) * jarak * .34
            naik = 5 * abs(sin(q * 5 + n * 1.3))
            el(c, x, y, 82 * k, 11 * k, "#000000", .16)
            h = y - 214 * k - naik * k
            kulit, gelap = _KULIT[n % 4]
            g = o["lambai"] * 24 * sin(q * 9 + n)
            _foto.orang(c, "bang_jaka", "gojag", x, h, k, ekspresi=_EKSPRESI[n % 4], ganti=dict(kulit=kulit, bayang=gelap),
                        tangan=[[-58, 176], [150 + g, -66]])
            for j in range(2 if o["kardus"] else 0):  # two cartons under one arm
                c.save()
                c.translate(x - 24 * k, h - (52 + j * 84) * k)
                c.scale(k * .54, k * .54)
                _kardus.satu(c, n + j)
                c.restore()
