from engine.gambar import *

OPSI = dict(tahun=2015, layar="ikon", warna="#E8743B")
_IKON = ("#F07A3C", "#3FA66B", "#8FC7D8", "#D9432F", "#F0B429")


def gambar(c, t, o):
    lama = o["tahun"] < 2018
    box(c, -58, -108, 116, 216, "#ECECF0" if lama else "#23233A", 18 if lama else 24)
    x, y, w, h = (-50, -82, 100, 158) if lama else (-52, -102, 104, 204)
    if lama:
        box(c, -14, -97, 28, 6, "#9A9AA6", 3)
        el(c, 0, 92, 10, 10, "#C9C9D2")
    c.save()
    rr(c, x, y, w, h, 3 if lama else 18)
    c.clip()
    jenis = o["layar"]
    box(c, x, y, w, h, {"peta": "#DDEBD0", "chat": "#F3EAD9", "toko": "#FFF9EC", "mati": "#15151F"}.get(jenis, "#4FA8D8"))
    if jenis == "ikon":
        for i in range(12):
            box(c, x + 12 + i % 3 * 28, y + 18 + i // 3 * 32, 21, 21, _IKON[(i * 2) % 5], 5)
    elif jenis == "peta":
        for a, b in (((x, y + 40), (x + w, y + 70)), ((x + 30, y), (x + 48, y + h)), ((x, y + 128), (x + w, y + 104))):
            line(c, [a, b], "#FFFFFF", 10)
        line(c, [(x + 42, y + 116), (x + 38, y + 56), (x + 76, y + 64)], o["warna"], 7)
        el(c, x + 42, y + 116, 9, 9, "#3F7FBF")
        el(c, x + 76, y + 52, 12, 12, "#D9432F")
        poly(c, [(x + 66, y + 58), (x + 86, y + 58), (x + 76, y + 74)], "#D9432F")
        el(c, x + 76, y + 52, 4, 4, "#FFFFFF")
    elif jenis == "chat":
        box(c, x, y, w, 24, o["warna"])
        for i, (kiri, q) in enumerate(((1, 58), (0, 46), (1, 40), (0, 62))):
            if t > i * .5 - .01:
                box(c, x + 8 if kiri else x + w - 8 - q, y + 34 + i * 29, q, 21, "#FFFFFF" if kiri else "#CDE8B5", 8)
    elif jenis == "toko":
        box(c, x, y, w, 26, o["warna"])
        for i in range(4):
            X, Y = x + 8 + i % 2 * 45, y + 34 + i // 2 * 60
            box(c, X, Y, 39, 34, _IKON[(i * 2 + 1) % 5], 5)
            box(c, X, Y + 39, 30, 6, "#8A7A70", 3)
            box(c, X, Y + 48, 20, 6, o["warna"], 3)
    c.restore()
    if not lama:
        box(c, -16, -96, 32, 9, "#15151F", 4)
