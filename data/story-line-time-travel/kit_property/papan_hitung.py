from engine.gambar import *

OPSI = dict(judul="PENUMPANG", angka="0/1", silang=0, tolak=0, basah=0, nyala=0, warna="#24304F", warna2="#FFD84D", lebar=430)


def gambar(c, t, o):
    """Score board that never leaves its place on the screen. Origin: its centre."""
    g = o["tolak"]
    c.translate(16 * g * sin(o["_t"] * 52), 0)
    c.scale(1 + .14 * o["nyala"], 1 + .14 * o["nyala"])
    w, h = o["lebar"], 156
    uk = min(44, 44 * (w - 46) / lebar_teks(c, str(o["judul"]), 44))
    box(c, -w / 2, -h / 2 + 8, w, h, "#000000", 26, .25)
    box(c, -w / 2, -h / 2, w, h, "#FFF9EC", 26)
    box(c, -w / 2 + 7, -h / 2 + 7, w - 14, h - 14, o["warna"], 21)
    if g > 0:
        box(c, -w / 2 + 7, -h / 2 + 7, w - 14, h - 14, "#D9432F", 21, .85 * g)
    text(c, str(o["judul"]), 0, -h / 2 + 50, uk, "#FFF9EC")
    n = int(o["silang"])
    x = -76 if n else 0
    text(c, str(o["angka"]), x, h / 2 - 22, min(84, 84 * (w - 44) / lebar_teks(c, str(o["angka"]) or "0", 84)), o["warna2"])
    for i in range(n):  # one cross for everyone who said no
        X, Y = 38 + i * 60, h / 2 - 50
        for q in (-1, 1):
            line(c, [(X - 17, Y - 17 * q), (X + 17, Y + 17 * q)], "#FF6B57", 12)
    if o["basah"]:
        for i in range(6):
            x0, u = -w / 2 + 40 + i * (w - 80) / 5, (o["_t"] * .8 + i * .37) % 1
            line(c, [(x0, h / 2 - 2), (x0, h / 2 + 8 + 10 * u)], "#BFE6FF", 9, o["basah"])
            el(c, x0, h / 2 + 14 + 90 * u * u, 6, 9, "#BFE6FF", o["basah"] * (1 - u))
    o["_catat"]("papan hitung", -w / 2, -h / 2, w / 2, h / 2)
