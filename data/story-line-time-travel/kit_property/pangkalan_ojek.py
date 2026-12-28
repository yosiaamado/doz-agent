from engine.gambar import *

OPSI = dict(tulisan="PANGKALAN OJEK", lebar=1000)


def gambar(c, t, o):
    """Where the drivers wait: two posts, a corrugated roof with a sign, a bench. Origin: the middle of its foot."""
    w = o["lebar"]
    el(c, 0, 0, w * .48, 18, "#000000", .13)
    box(c, -w * .43, -430, w * .86, 270, "#C9A06A")
    for i in range(1, 9):
        line(c, [(-w * .43 + i * w * .0955, -430), (-w * .43 + i * w * .0955, -162)], "#A97F48", 5, .7)
    for q in (-1, 1):
        box(c, q * w * .44 - 13, -720, 26, 720, "#8E5836", 5)
    n = int(w / 50)
    for i in range(n + 1):  # roof
        x = -w / 2 + i * w / n
        poly(c, [(x - w / n / 2, -716), (x + w / n / 2, -716), (x + w / n / 2 + (x / w) * 46, -650), (x - w / n / 2 + (x / w) * 46, -650)], "#7FA3B5" if i % 2 else "#93B6C6")
    s = str(o["tulisan"])
    if s:
        box(c, -w * .4, -652, w * .8, 104, "#FFD84D", 12)
        box(c, -w * .4 + 8, -644, w * .8 - 16, 88, "#24304F", 8)
        text(c, s, 0, -578, min(66, 66 * (w * .8 - 50) / lebar_teks(c, s, 66)), "#FFD84D")
    for x in (-w * .34, 0, w * .34):
        box(c, x - 11, -120, 22, 120, "#6B4226")
    box(c, -w * .4, -140, w * .8, 32, "#A5673E", 8)
    box(c, -w * .4, -116, w * .8, 8, "#6B4226", 3)
