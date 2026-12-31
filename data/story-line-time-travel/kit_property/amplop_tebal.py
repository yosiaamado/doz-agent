from engine.gambar import *

OPSI = dict(judul="GANTI PANEN", jari="", sisi="dua")


def gambar(c, t, o):
    """A plain brown envelope so full of notes that it won't close. Origin: its middle; 460 x 300."""
    for i, (x, r) in enumerate(((-30, -.05), (34, .05), (4, 0))):
        c.save()
        c.translate(x, -128 + i * 14)
        c.rotate(r)
        box(c, -176, -62, 352, 150, "#8E2F3B", 8)
        box(c, -172, -58, 344, 146, ("#C4515A", "#D9636B", "#C4515A")[i], 7)
        box(c, -150, -44, 300, 60, "#FBE3DF", 6, .45)
        c.restore()
    box(c, -222, -140, 464, 302, "#000000", 12, .16)
    box(c, -230, -150, 460, 300, "#D9B27C", 12)
    box(c, -230, 104, 460, 46, "#C1965A", 12, .7)
    for y in (118, 130):
        line(c, [(-214, y), (214, y)], "#A97F48", 4, .6)
    poly(c, [(-230, -146), (230, -146), (200, -104), (-200, -104)], "#C99E64")
    s = str(o["judul"])
    if s:
        text(c, s, 0, 34, min(72, 72 * 340 / lebar_teks(c, s, 72)), "#5A3A1E")
    if o["jari"]:
        for q in {"dua": (-1, 1), "kiri": (-1,), "kanan": (1,)}[o["sisi"]]:
            for i in range(4):
                line(c, [(q * 244, 6 + i * 30), (q * (198 - (i % 3 == 1) * 8), 2 + i * 30)], o["jari"], 28)
