from engine.gambar import *

OPSI = dict(lebar=330, tinggi=720, bantal=True, warna="#B5533F", warna2="#F0C27E")


def gambar(c, t, o):
    """A woven mat on the floor seen from above, a pillow at its upper end. Origin: its centre."""
    w, h = o["lebar"], o["tinggi"]
    box(c, -w / 2 + 6, -h / 2 + 9, w, h, "#000000", 10, .22)
    box(c, -w / 2, -h / 2, w, h, o["warna2"], 10)
    box(c, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, o["warna"], 6)
    n = int(h // 74)
    for i in range(n):
        y = -h / 2 + 44 + i * (h - 80) / max(1, n - 1)
        line(c, [(-w / 2 + 26, y), (w / 2 - 26, y)], o["warna2"], 6, .55)
    if o["bantal"]:
        y = -h / 2 + 96
        box(c, -w * .43, y - 70, w * .86, 150, "#000000", 46, .16)
        box(c, -w * .43, y - 78, w * .86, 150, "#FFFFFF", 46)
        box(c, -w * .33, y - 56, w * .66, 106, "#E6EDF6", 36)
