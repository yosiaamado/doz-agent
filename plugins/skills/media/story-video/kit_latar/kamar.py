from engine.gambar import *

OPSI = dict(waktu="siang")
_WARNA = {
    "siang": dict(dinding="#F3D9A4", garis="#E9C684", lantai="#B9794A", lis="#8E5836", kusen="#FFF3DB",
                  tirai="#E8743B", batang="#8E5836", kayu="#9A5E38", kasur="#FFF7E6"),
    "malam": dict(dinding="#2B3558", garis="#232C4B", lantai="#1A2038", lis="#141A30", kusen="#3C4770",
                  tirai="#3A4575", batang="#1B2344", kayu="#39304A", kasur="#4B5682"),
}
JENDELA = (1080, 130, 560, 390)


def _luar_siang(c, x, y, w, h):
    grad(c, 0, y, 0, y + h, [(0, "#8FD3EC"), (1, "#FFE9B8")])
    c.paint()
    el(c, x + 420, y + 130, 56, 56, "#FFF6CF")
    for a, b in ((60, 90), (250, 60)):
        for i in range(3):
            el(c, x + a + i * 34, y + b - (i == 1) * 14, 34, 22, "#FFFFFF", .9)
    poly(c, [(x - 20, y + 400), (x - 20, y + 290), (x + 120, y + 225), (x + 260, y + 290), (x + 260, y + 400)], "#C5553A")
    for i in range(9):
        box(c, x + 270 + i * 36, y + 310, 20, 100, "#A9714A", 5)
    box(c, x + 262, y + 335, 330, 12, "#8E5A38")


def _luar_malam(c, x, y, w, h):
    grad(c, 0, y, 0, y + h, [(0, "#101938"), (1, "#33406F")])
    c.paint()
    el(c, x + 420, y + 100, 44, 44, "#F3EBCB")
    el(c, x + 402, y + 90, 40, 40, "#141E3F")
    r = random.Random(3)
    for _ in range(26):
        el(c, x + r.random() * w, y + r.random() * 190, 2.2, 2.2, "#FFFFFF", .8)
    for i in range(9):
        t, X = 90 + r.random() * 150, x + i * 66
        box(c, X, y + h - t, 60, t, "#18213F")
        for a in range(3):
            for b in range(int(t / 28)):
                if r.random() < .45:
                    box(c, X + 9 + a * 17, y + h - t + 12 + b * 28, 9, 13, "#F5C35B")


def _hiasan_siang(c):
    box(c, 180, 170, 230, 300, "#3FA6A0", 6)
    el(c, 295, 300, 70, 70, "#FFF3DB")
    poly(c, [(295, 250), (312, 287), (350, 290), (320, 315), (330, 352), (295, 332), (260, 352), (270, 315),
             (240, 290), (278, 287)], "#E8743B")
    box(c, 215, 410, 160, 16, "#FFF3DB", 8)
    box(c, 540, 330, 330, 18, "#8E5836", 4)
    for i, h in enumerate(("#D9534F", "#3F7FBF", "#F0B429", "#3FA66B", "#B8405E")):
        box(c, 560 + i * 34, 250 + (i % 3) * 10, 28, 80 - (i % 3) * 10, h, 3)
    el(c, 800, 282, 40, 40, "#4FA8D8")
    el(c, 790, 275, 20, 14, "#6DBE6B")
    box(c, 794, 320, 12, 12, "#8E5836")


def _hiasan_malam(c):
    box(c, 200, 200, 300, 200, "#39446E", 8)
    box(c, 214, 214, 272, 172, "#2F3960", 4)
    poly(c, [(230, 380), (320, 280), (380, 340), (420, 300), (480, 380)], "#424E7E")


def lapis(o):
    w_, siang = _WARNA[o["waktu"]], o["waktu"] == "siang"

    def ruang(c):
        penuh(c, w_["dinding"])
        for i in range(-6, 30):
            box(c, i * 90, -700, 40, 1600, w_["garis"], 0, .55)
        box(c, -600, 880, 3200, 1100, w_["lantai"])
        box(c, -600, 868, 3200, 16, w_["lis"])
        x, y, w, h = JENDELA
        box(c, x - 26, y - 26, w + 52, h + 52, w_["kusen"], 10)
        c.save()
        rr(c, x, y, w, h, 4)
        c.clip()
        (_luar_siang if siang else _luar_malam)(c, x, y, w, h)
        c.restore()
        box(c, x + w / 2 - 7, y, 14, h, w_["kusen"])
        for q in (0, 1):
            X = x + w - 40 if q else x - 90
            poly(c, [(X, y - 60), (X + 130, y - 60), (X + (130 if q else 90), y + 470), (X + (30 if q else 0), y + 470)],
                 w_["tirai"])
        box(c, x - 120, y - 72, w + 240, 16, w_["batang"], 8)
        (_hiasan_siang if siang else _hiasan_malam)(c)
        box(c, 380, 540, 46, 400, w_["kayu"], 14)
        box(c, 400, 790, 1150, 90, w_["kayu"], 10)
        box(c, 1520, 690, 42, 250, w_["kayu"], 14)
        box(c, 420, 730, 1110, 80, w_["kasur"], 22)

    return [dict(gambar=ruang)]
