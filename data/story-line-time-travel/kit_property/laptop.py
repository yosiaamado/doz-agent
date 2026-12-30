from engine.gambar import *

OPSI = dict(sisi="belakang", layar="kode", warna="#5B6275", teks="", tutup=0)


def _layar(c, o, x, y, w, h):
    s, jenis = o["_t"], o["layar"]
    box(c, x, y, w, h, {"kode": "#1E2233", "grafik": "#FFF9EC", "aplikasi": "#FFF9EC", "error": "#2D5FB8", "isi": "#8FD0C8"}.get(jenis, "#12131C"))
    if jenis == "kode":
        warna = ("#6FE3FF", "#FFE08A", "#8FE39A", "#F58F8F")
        r = random.Random(4)
        for i in range(8):
            X = x + 18 + (0, 1, 2, 2, 1, 2, 1, 0)[i] * 22
            for j in range(3):
                q = 24 + r.random() * 44
                if (i * 3 + j) < s * 5 % 40 + 6 and X + q < x + w - 12:
                    box(c, X, y + 16 + i * (h - 24) / 8, q, 9, warna[(i + j) % 4], 4)
                X += q + 10
    elif jenis == "grafik":
        for i, v in enumerate((.2, .3, .28, .45, .62, .85)):
            box(c, x + 24 + i * (w - 40) / 6, y + h - 16 - v * (h - 40), (w - 40) / 6 - 12, v * (h - 40), "#3FA66B", 4)
    elif jenis == "aplikasi":
        box(c, x, y, w, h * .2, "#E8743B")
        for i in range(8):
            box(c, x + 20 + i % 4 * (w - 24) / 4, y + h * .3 + i // 4 * h * .34, (w - 24) / 4 - 16, h * .27, ("#A8D0C0", "#F2D6A2", "#F0B429", "#8FC7D8")[i % 4], 6)
    elif jenis == "error":
        text(c, ":(", x + w * .2, y + h * .48, h * .32, "#FFFFFF")
        for i in range(3):
            box(c, x + w * .12, y + h * (.6 + i * .1), w * (.6 - i * .15), 8, "#FFFFFF", 4, .8)
    elif jenis == "isi":  # whatever the scene puts there, measured from the middle of the screen
        c.save()
        c.translate(x + w / 2, y + h / 2)
        o["_isi"](c)
        c.restore()
    if o["teks"]:
        text(c, str(o["teks"]), x + w / 2, y + h / 2 + 12, 34, "#FFFFFF" if jenis not in ("grafik", "aplikasi") else TINTA)


def gambar(c, t, o):
    if o["sisi"] == "belakang":
        c.save()
        c.scale(1, 1 - .94 * cl(o["tutup"]))  # the lid coming down
        box(c, -150, -205, 300, 205, o["warna"], 14)
        box(c, -150, -14, 300, 14, "#3A3F4E")
        el(c, 0, -106, 20, 20, "#FFFFFF", .85)
        c.restore()
        box(c, -172, -6, 344, 16, "#454B5B", 8)
        return
    box(c, -190, -250, 380, 250, "#2C303C", 14)
    c.save()
    rr(c, -174, -236, 348, 218, 5)
    c.clip()
    _layar(c, o, -174, -236, 348, 218)
    c.restore()
    poly(c, [(-190, 0), (190, 0), (236, 62), (-236, 62)], o["warna"])
    poly(c, [(-166, 8), (166, 8), (188, 38), (-188, 38)], "#3A3F4E")
    poly(c, [(-44, 42), (44, 42), (50, 58), (-50, 58)], "#7B8296")
