import importlib.util
import os

from engine import rangka
from engine.gambar import *


def _muat(jenis, nama):
    s = importlib.util.spec_from_file_location("kit_bi_" + nama, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", jenis, nama + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_istri, _tangan = _muat("kit_karakter", "istri_jaka"), _muat("kit_property", "tangan_pinggang")
OPSI = dict(warna="#2A1840", mata=1, condong=0)


def gambar(c, t, o):
    """Her shadow on the wall, in one colour. Origin: her hip. Drawn from the character herself, so it is the same shape."""
    C = _istri.VARIAN["biasa"]
    p = rangka.pose_awal(C)
    p.update(tangan=[[-84, 62], [84, 62]], miring=o["condong"], mata="tutup")
    c.push_group()
    rangka.tokoh(c, C, p)
    _tangan.gambar(c, t, dict(_tangan.OPSI))
    m = c.pop_group()
    col(c, o["warna"])
    c.mask(m)
    if o["mata"] > 0:  # two angry eyes
        c.save()
        c.translate(0, -C["T"] - 86)
        c.rotate(o["condong"])
        for q in (-1, 1):
            poly(c, [(q * 14, 8), (q * 60, -16), (q * 54, 16), (q * 26, 20)], "#FFE08A", o["mata"])
        c.restore()
