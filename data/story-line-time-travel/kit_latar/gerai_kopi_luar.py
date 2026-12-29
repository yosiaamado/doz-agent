import importlib.util
import os

from engine.gambar import *


def _muat(nama):
    s = importlib.util.spec_from_file_location("latar_luar_" + nama, os.path.join(os.path.dirname(os.path.abspath(__file__)), nama + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_kota, _gerai = _muat("jalan_kota"), _muat("gerai_kopi")
OPSI = dict(waktu="siang", tahun=2017, buka=True, nama="KOPI KENALAN")


def lapis(o):
    def toko(c):
        x0, x1 = 420, 1500
        box(c, x0, 60, x1 - x0, 740, "#F6E3C5")
        box(c, x0 - 16, 40, x1 - x0 + 32, 30, "#7A4B34", 6)
        for i in range(4):  # upstairs windows
            box(c, x0 + 70 + i * 260, 96, 150, 66, "#CDEBEA", 6)
        box(c, x0, 740, x1 - x0, 60, "#B9774A")
        if not o["buka"]:  # before the shop: a shutter
            box(c, 480, 380, 960, 420, "#9AA3AF", 6)
            for i in range(14):
                box(c, 480, 396 + i * 30, 960, 5, "#7E8794")
            box(c, 780, 500, 360, 150, "#FFD84D", 10)
            text(c, "DISEWAKAN", 960, 594, 56, "#2B3450")
            return
        _gerai.papan(c, 960, 184, 960, 176, str(o["nama"]))
        for i in range(12):  # awning
            poly(c, [(470 + i * 82, 376), (552 + i * 82, 376), (556 + i * 83 - 6, 440), (464 + i * 83, 440)], "#E8743B" if i % 2 else "#FFF3DB")
        box(c, 500, 440, 220, 360, "#7A4B34")  # open door, warm inside
        box(c, 518, 452, 184, 348, "#FFD9A0")
        poly(c, [(518, 452), (478, 440), (478, 822), (518, 800)], "#8E5836")
        box(c, 770, 452, 660, 292, "#7A4B34", 8)  # window with the counter behind it
        box(c, 786, 466, 628, 264, "#FFE3B0")
        for i in range(5):
            box(c, 800 + i * 124, 540, 100, 10, "#8E5836", 3)
            for j in range(3):
                box(c, 808 + i * 124 + j * 30, 512, 20, 28, ("#FFFFFF", "#E8743B", "#8A4B2E")[j], 3)

    dasar = _kota.lapis(dict(_kota.OPSI, waktu=o["waktu"], tahun=o["tahun"], trotoar=220))
    return [dict(x, paralaks=1) for x in dasar] + [dict(gambar=toko)]
