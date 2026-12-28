from engine.gambar import *

OPSI = dict(nyala="merah", tinggi=560)


def gambar(c, t, o):
    """Traffic light on a post. Origin: the middle of its foot."""
    h = o["tinggi"]
    el(c, 0, 2, 46, 11, "#000000", .16)
    box(c, -11, -h, 22, h, "#3A3F4E", 6)
    box(c, -34, -14, 68, 18, "#2B2E3A", 6)
    box(c, -66, -h - 250, 132, 300, "#23263A", 30)
    for i, (n, w) in enumerate((("merah", "#FF4B3A"), ("kuning", "#FFD84D"), ("hijau", "#4FD07A"))):
        y = -h - 198 + i * 98
        if n == o["nyala"]:
            glow(c, 0, y, 130, w, .75)
            el(c, 0, y, 39, 39, w)
            el(c, -12, y - 13, 10, 8, "#FFFFFF", .6)
        else:
            el(c, 0, y, 39, 39, "#3D4157")
