import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_foto_orang", os.path.join(os.path.dirname(os.path.abspath(__file__)), "foto_keluarga.py"))
_foto = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_foto)

OPSI = dict(siapa="bang_jaka", varian="gojag", ekspresi="senyum", tangan=None, lirik=[0, 0], kaki=True, baju="", muka="", setengah=False)


def gambar(c, t, o):
    """Somebody from the kit who neither talks nor blinks. Origin: the hip."""
    _foto.orang(c, o["siapa"], o["baju"] or o["varian"], 0, 0, 1, ekspresi=o["muka"] or o["ekspresi"], tangan=o["tangan"], lirik=o["lirik"], kaki=o["kaki"] and not o["setengah"])
