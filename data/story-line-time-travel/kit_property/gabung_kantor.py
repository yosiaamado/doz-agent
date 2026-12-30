from engine.gambar import *

OPSI = dict(satu=0, pergi=0)
_G = (("#3F7FBF", "SANGU"), ("#A9714A", "KOPI"), ("#7D5A9B", "TIKTUK"))
_K = (("#E3A877", "#3F7FBF", "#2A1B1E"), ("#A9714A", "#A9714A", "#5E3420"), ("#D99A68", "#7D5A9B", "#2A1B1E"))


def _gedung(c, w, h, warna, nama):
    box(c, -w / 2, -h, w, h, warna, 14)
    box(c, w / 2 - 26, -h, 26, h, "#000000", 10, .12)
    box(c, -w / 2 - 10, -h - 14, w + 20, 30, "#FFF9EC", 10)
    text(c, nama, 0, -h + 78, min(54, 54 * (w - 36) / lebar_teks(c, nama, 54)), "#FFF9EC")
    box(c, -w / 2 + 24, -h + 108, w - 48, h - 122, "#FFF3DB", 8)


def _kasir(c, i, kardus):
    """A cashier: head, shirt, legs with shoes; behind a till, or outside with a box."""
    kul, baju, ram = _K[i]
    for q in (-1, 1):
        line(c, [(q * 17, -70), (q * 17, -14)], "#33384C", 24)
        el(c, q * 20, -8, 20, 10, "#23202C")
    box(c, -46, -168, 92, 108, baju, 30)
    el(c, 0, -206, 48, 47, ram)
    el(c, 0, -198, 42, 40, kul)
    el(c, -14, -196, 5, 7, TINTA)
    el(c, 14, -196, 5, 7, TINTA)
    c.new_path()
    if kardus:
        c.arc(0, -168, 11, pi + .3, -.3)
    else:
        c.arc(0, -184, 11, .3, pi - .3)
    garis(c, TINTA, 4)
    if kardus:
        box(c, -56, -134, 112, 72, "#C99A60", 6)
        box(c, -8, -134, 16, 72, "#F5E6A8")
        for q in (-1, 1):
            line(c, [(q * 48, -146), (q * 64, -104), (q * 50, -92)], kul, 20)
    else:
        for q in (-1, 1):
            line(c, [(q * 46, -146), (q * 54, -108), (q * 34, -88)], kul, 20)
        box(c, -70, -84, 140, 84, "#8A7A70", 8)
        box(c, -42, -122, 84, 44, "#3A3F4E", 8)
        box(c, -32, -114, 64, 20, "#7FE09B", 4)


def gambar(c, t, o):
    """Three offices with a cashier each run together into one GOTONG with one cashier; the other two stand outside. Origin: the floor in the middle."""
    u, p = ease(o["satu"], 0, 1), ease(o["pergi"], 0, 1)
    box(c, -600, 0, 1200, 14, "#8A93A5", 7)
    if u < .97:
        for i in (0, 2, 1):
            c.save()
            c.translate((i - 1) * 316 * (1 - u), 0)
            _gedung(c, 284, 470, *_G[i])
            c.restore()
    else:
        _gedung(c, 420, 520, "#C4405A", "GOTONG")
    for i in (0, 2, 1):
        x = (i - 1) * lerp(316, 112, u) + (i - 1) * 226 * p
        c.save()
        c.translate(x, -14 if p < .3 or i == 1 else 0)
        _kasir(c, i, i != 1 and p > .3)
        c.restore()
