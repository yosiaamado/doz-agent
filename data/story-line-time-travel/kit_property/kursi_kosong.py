import importlib.util
import os

from engine.gambar import *

_d = os.path.dirname(os.path.abspath(__file__))


def _ambil(n):
    s = importlib.util.spec_from_file_location("kit_kosong_" + n, os.path.join(_d, n + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_kas = _ambil("buku_kas")
OPSI = dict(baris=10)


def _kursi(c, w, g):
    el(c, 0, 226, 130, 16, "#000000", .16)
    line(c, [(0, 20), (0, 176)], "#3A3F4E", 26)
    for x in (-104, 104):
        line(c, [(0, 176), (x, 210)], "#3A3F4E", 18)
    box(c, -100, -270, 200, 240, g, 50)
    box(c, -86, -258, 172, 214, w, 42)
    box(c, -108, -22, 216, 52, w, 20)
    box(c, -108, 8, 216, 22, g, 10)


def gambar(c, t, o):
    """A hundred empty office chairs, ten rows of ten. Origin: the floor under the middle of the front row; 900 wide there."""
    n = int(o["baris"])
    for b in range(n):
        u = (b / (n - 1)) ** 1.35 if n > 1 else 1  # 0 at the back
        s = lerp(.15, .37, u)
        y = lerp(-392, 0, u)
        for k in range(10):
            x = (k - 4.5) * lerp(62, 96, u)
            sari = b == n - 1 and k == 4
            c.save()
            c.translate(x, y - 226 * s)
            c.scale(s, s)
            if sari:
                _kursi(c, "#E58A7B", "#CB6F61")
                c.translate(0, -84)
                c.scale(.5, .5)
                c.rotate(-.06)
                _kas.gambar(c, 0, dict(_kas.OPSI))
            else:
                _kursi(c, ("#8FA6C2", "#849BB8")[(b + k) % 2], "#6F86A3")
            c.restore()
