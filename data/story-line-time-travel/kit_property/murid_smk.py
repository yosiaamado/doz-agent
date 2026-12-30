import importlib.util
import os

from engine import rangka
from engine.gambar import *


def _kit(nama, jenis):
    s = importlib.util.spec_from_file_location("kit_murid_" + nama, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_" + jenis, nama + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_w, _f = _kit("wulan", "karakter"), _kit("foto_cucu", "property")
OPSI = dict(siapa="laki", langkah=0, ekspresi="senyum", lirik=0)


def _kemeja(c, belakang):
    poly(c, [(-20, 0), (20, 0), (0, 36)], "#B97F52")
    poly(c, [(-10, 32), (10, 32), (16, 132), (0, 152), (-16, 132)], "#5B6275")
    for q in (-1, 1):
        poly(c, [(0, 42), (q * 14, -4), (q * 48, 0), (q * 34, 46)], "#EDEADF")


def gambar(c, t, o):
    """Wulan's classmates in the same uniform: `laki` (a boy) or `hijab` (a girl with a white headscarf). Origin: like a standing character, feet 215 (boy) or 58 (girl) lower."""
    if o["siapa"] == "laki":
        C = dict(kulit="#B97F52", bayang="#98643C", baju="#FFFDF6", baju2="#DDD9CC", celana="#7C8596", T=204, w=76, kaki=176, dewasa=True, rambut=lambda c, b: (el(c, 0, 0, 94, 90, "#B97F52"), _f._laki(c, b)), motif=_kemeja)
    else:
        def kerudung(c, b):
            c.new_path()
            c.arc(0, 0, 108, 0, 2 * pi)
            c.new_sub_path()
            c.arc_negative(0, 7, 78, 2 * pi, 0)
            col(c, "#F4F2EA")
            c.fill()
            poly(c, [(-96, 52), (-62, 72), (0, 90), (62, 72), (96, 52), (84, 150), (0, 172), (-84, 150)], "#F4F2EA")
            line(c, [(-30, 104), (0, 140), (30, 104)], "#D3CFC2", 5)
        C = dict(_w.VARIAN["sekolah"], rambut=kerudung, sanggul=None)
    p = rangka.pose_awal(C)
    p.update(napas=8 * abs(sin(o["_t"] * 9)) * o["langkah"], lirik=[o["lirik"], 0], kedip=1. if (o["_t"] + 1.3) % 3.3 < .13 else 0., mulut="senyum" if o["ekspresi"] == "senyum" else "datar")
    rangka.tokoh(c, C, p)
