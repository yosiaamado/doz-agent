import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_ratih_perut", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_karakter", "ratih.py"))
_ratih = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_ratih)

OPSI = dict(rx=128, ry=104, kulit="#D99A68", tangan=True)


def gambar(c, t, o):
    """Ratih's belly alone, with her hand resting on it, for a small round picture. Origin: the middle of the belly."""
    c.save()
    c.translate(0, -152)
    _ratih._baju_hamil(c, o["rx"], o["ry"], 152, False)
    c.restore()
    if o["tangan"]:
        line(c, [(-o["rx"] - 20, -18), (-36, -o["ry"] * .5)], o["kulit"], 34)
        for i in range(4):
            line(c, [(-40, -o["ry"] * .5 - 10 + i * 9), (14 - abs(i - 1) * 8, -o["ry"] * .5 - 8 + i * 15)], o["kulit"], 17)
