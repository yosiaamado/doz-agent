from engine.gambar import *

OPSI = dict(nilai="20.000", warna="#57A96C", gelap="#3C8552", lusuh=False)


def gambar(c, t, o):
    """One banknote of our own design, centred on the origin."""
    g, d = o["warna"], o["gelap"]
    box(c, -150, -66, 300, 144, "#000000", 10, .16)
    box(c, -150, -72, 300, 144, "#E9F3DF", 10)
    box(c, -140, -62, 280, 124, g, 6)
    el(c, -84, 0, 46, 46, d)
    bintang(c, -84, 2, 34, "#E9F3DF")
    for x in (-134, 122):
        for y in (-56, 44):
            box(c, x, y, 12, 12, "#E9F3DF", 3)
    text(c, str(o["nilai"]), 42, 20, 50, "#FFFFFF", tepi=d, tebal_tepi=9)
    if o["lusuh"]:
        line(c, [(-20, -70), (-14, 0), (-22, 70)], d, 4, .7)
        poly(c, [(150, -72), (118, -72), (150, -44)], "#C9DDB9")
