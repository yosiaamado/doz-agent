from engine.gambar import *

OPSI = dict(teks="OM\nTERKEREN", warna="#D9432F")


def gambar(c, t, o):
    """A child's drawing: a stick man with a crown and a star, wobbly letters."""
    box(c, -156, -112, 320, 236, "#000000", 6, .15)
    box(c, -160, -118, 320, 236, "#FFFDF6", 6)
    x = -98
    el(c, x, -38, 27, 27, "#3F7FBF")
    el(c, x, -38, 20, 20, "#FFFDF6")
    for q in (-1, 1):
        el(c, x + q * 8, -42, 3, 4, "#3F7FBF")
        line(c, [(x, 8), (x + q * 34, -14)], "#3F7FBF", 7)
        line(c, [(x, 48), (x + q * 20, 92)], "#3F7FBF", 7)
    line(c, [(x, -12), (x, 48)], "#3F7FBF", 7)
    c.new_path()
    c.arc(x, -37, 10, .3, pi - .3)
    garis(c, "#3F7FBF", 4)
    poly(c, [(x - 24, -62), (x - 28, -92), (x - 11, -76), (x, -98), (x + 11, -76), (x + 28, -92), (x + 24, -62)], "#F0B429")
    baris = str(o["teks"]).split("\n")
    for i, s in enumerate(baris):
        u = 60 if len(s) < 5 else 36
        X = 50 - lebar_teks(c, s, u) / 2
        for j, h in enumerate(s):
            c.save()
            c.translate(X, -28 + i * 62 + 4 * sin(j * 2.3))
            c.rotate(.09 * sin(j * 1.7 + i))
            text(c, h, 0, 0, u, o["warna"], rata="l")
            c.restore()
            X += lebar_teks(c, h, u)
    bintang(c, 130, -84, 20, "#F0B429")
    bintang(c, 124, 88, 15, "#57A96C")
