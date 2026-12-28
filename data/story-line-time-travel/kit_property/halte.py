from engine.gambar import *

OPSI = dict(tulisan="", warna="#C4515A", lebar=860, tinggi=860, hujan=0)


def gambar(c, t, o):
    """Bus shelter seen from the front. Origin: the middle of its foot."""
    w, h, g = o["lebar"], o["tinggi"], o["warna"]
    box(c, -w * .42, -h + 90, w * .84, h - 210, "#DCEBF2", 0, .3)
    for i in range(4):  # glass back wall
        box(c, -w * .42 + i * w * .28 - 5, -h + 90, 10, h - 210, "#7B8296")
    box(c, -w * .42, -130, w * .84, 12, "#7B8296")
    for q in (-1, 1):
        box(c, q * w * .44 - 13, -h + 40, 26, h - 40, "#5B6275", 6)
        box(c, q * w * .44 - 28, -14, 56, 16, "#3A3F52", 5)
    box(c, -w / 2, -h + 60, w, 22, "#7E2B33", 8)
    box(c, -w / 2 - 14, -h, w + 28, 70, g, 20)
    if o["tulisan"]:
        text(c, str(o["tulisan"]), 0, -h + 52, 48, "#FFF9EC")
    if o["hujan"] > 0:
        for i in range(13):
            x, u = -w / 2 + 14 + i * w / 12.6, (o["_t"] * 1.3 + i * .41) % 1
            el(c, x, -h + 86 + 330 * u * u, 6, 12, "#CFE4F2", o["hujan"] * .9 * (1 - u))
