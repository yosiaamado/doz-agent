import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_hp_tiktuk", os.path.join(os.path.dirname(os.path.abspath(__file__)), "hp_tiktuk.py"))
_hp = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_hp)

OPSI = dict(jadi=1, video="helm", baris=[1, 3, 5, 7])


def gambar(c, t, o):
    """One phone passes its video to three, they to five, to seven. Origin: the first phone's middle; 1000 wide, 1100 high downwards."""
    n = len(o["baris"])
    u = o["jadi"] * n
    letak = []
    for i, k in enumerate(o["baris"]):
        s = (2.1, 1.35, .95, .74)[min(i, 3)]
        y = (0, 420, 730, 975)[min(i, 3)]
        letak.append([((j - (k - 1) / 2) * min(300, 960 / k), y, s) for j in range(k)])
    for i in range(1, n):  # the lines first
        for j, (x, y, s) in enumerate(letak[i]):
            v = cl((u - i) * 1.6 - .3 * j / len(letak[i]))
            if v > 0:
                a = min(letak[i - 1], key=lambda p: abs(p[0] - x))
                y0 = a[1] + 108 * a[2]
                line(c, [(a[0], y0), (lerp(a[0], x, v), lerp(y0, y - 108 * s, v))], "#FFD84D", 9)
    for i, br in enumerate(letak):
        for j, (x, y, s) in enumerate(br):
            v = 1 if i == 0 else back((u - i) * .5 - .15 * j / len(br), .22, .28)
            if v <= 0:
                continue
            c.save()
            c.translate(x, y)
            c.scale(s * v, s * v)
            _hp.gambar(c, t, dict(_hp.OPSI, video=[o["video"]], _t=o["_t"] + j * .31 + i, tahun=2018, nama=i < 2))
            c.restore()
