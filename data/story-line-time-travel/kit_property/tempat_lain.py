import importlib.util
import os

from engine.gambar import *

OPSI = dict(nama="kamar_kos", opsi=[], bagian="semua")
_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_latar")
_MODUL = {}


def gambar(c, t, o):
    """Draws another background over this one, so that a cut inside a scene can go to another place."""
    if o["nama"] not in _MODUL:
        s = importlib.util.spec_from_file_location("latar_" + o["nama"], os.path.join(_DIR, o["nama"] + ".py"))
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        _MODUL[o["nama"]] = m
    m = _MODUL[o["nama"]]
    semua = m.lapis({**m.OPSI, **dict(o["opsi"])})
    for x in {"semua": semua, "belakang": semua[:-1], "depan": semua[-1:]}[o["bagian"]]:
        x["gambar"](c)
