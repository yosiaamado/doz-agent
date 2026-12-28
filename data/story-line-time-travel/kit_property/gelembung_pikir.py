from engine.gambar import *

OPSI = dict(jari=185, titik="tanpa", ekor=None)
_TITIK = {"kanan": [(255, 140, 24), (210, 100, 32)], "kiri": [(-255, 140, 24), (-210, 100, 32)], "tanpa": []}


def gambar(c, t, o):
    r = o["jari"]
    for x, y, q in _TITIK.get(o["titik"], []):
        el(c, x, y, q, q, "#FFFFFF", .95)
    if o["ekor"]:  # dots from the cloud's edge to whoever is thinking
        ex, ey = o["ekor"]
        d = math.hypot(ex, ey)
        for i in range(5):
            u = lerp(min(.9, r * 1.12 / d), 1, i / 4)
            el(c, ex * u, ey * u, 26 - i * 4, 26 - i * 4, "#FFFFFF", .95)
    for i in range(8):
        el(c, r * .72 * cos(i * pi / 4) * 1.12, r * .62 * sin(i * pi / 4), r * .45, r * .45, "#FFFFFF")
    el(c, 0, 0, r, r * .8, "#FFFFFF")
    o["_isi"](c)
