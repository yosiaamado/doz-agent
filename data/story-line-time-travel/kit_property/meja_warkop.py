from engine.gambar import *

OPSI = dict(lebar=720, tinggi=280, warna="#3FA6A0", warna2="#FFF9EC")


def gambar(c, t, o):
    """Stall table under a checked plastic cloth. Origin: the middle of its front top edge."""
    w, h, k = o["lebar"], o["tinggi"], 44 if o["lebar"] > 400 else 26
    el(c, 0, h + 4, w * .54, 20, "#000000", .16)
    for q in (-1, 1):
        box(c, q * (w / 2 - 34) - 14, h - 60, 28, 64, "#6E4630", 5)
    c.save()
    c.new_path()  # top and hanging cloth, scalloped edge
    c.move_to(-w / 2 + 34, -40)
    c.line_to(w / 2 - 34, -40)
    c.line_to(w / 2, 0)
    c.line_to(w / 2, h - 46)
    n = max(4, round(w / 90))
    for i in range(n):
        x = w / 2 - (i + .5) * w / n
        c.curve_to(x + w / n * .4, h - 22, x - w / n * .4, h - 22, x - w / n / 2, h - 46)
    c.line_to(-w / 2, 0)
    c.close_path()
    c.clip()
    box(c, -w / 2, -44, w, h + 60, o["warna2"])
    m = int(w / k / 2) + 2
    for i in range(-m, m):
        if i % 2:
            box(c, i * k, 0, k, h, o["warna"], 0, .5)
            poly(c, [(i * k, 0), ((i + 1) * k, 0), ((i + 1) * k * .92, -40), (i * k * .92, -40)], o["warna"], .5)
    for j in range(int(h / k) + 1):
        if j % 2 == 0:
            box(c, -w / 2, j * k, w, k, o["warna"], 0, .5)
    box(c, -w / 2, -24, w, 14, o["warna"], 0, .4)
    box(c, -w / 2, 0, w, h, "#000000", 0, .1)
    box(c, -w / 2, 0, w, 10, "#000000", 0, .12)
    c.restore()
