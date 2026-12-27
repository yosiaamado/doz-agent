from engine.gambar import *

OPSI = dict(jari=185, titik="tanpa")
_TITIK = {"kanan": [(255, 140, 24), (210, 100, 32)], "kiri": [(-255, 140, 24), (-210, 100, 32)], "tanpa": []}


def gambar(c, t, o):
    r = o["jari"]
    for x, y, q in _TITIK.get(o["titik"], []):
        el(c, x, y, q, q, "#FFFFFF", .95)
    for i in range(8):
        el(c, r * .72 * cos(i * pi / 4) * 1.12, r * .62 * sin(i * pi / 4), r * .45, r * .45, "#FFFFFF")
    el(c, 0, 0, r, r * .8, "#FFFFFF")
    o["_isi"](c)
