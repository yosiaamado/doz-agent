from engine.gambar import *

OPSI = dict(baris=["Udin 2", "Joko 1", "Udin 3", "Tono 2", "Udin 4", "Udin lagi"], turun=1, judul="UTANG", ukuran=58)


def gambar(c, t, o):
    """Long strip of paper with who still has to pay. Origin: the middle of its top edge; 330 wide, 84 per line."""
    b = o["baris"]
    h = lerp(150, 150 + 84 * len(b), cl(o["turun"]))
    box(c, -158, 8, 330, h, "#000000", 6, .16)
    box(c, -165, 0, 330, h, "#FFF3DB", 6)
    c.save()
    c.rectangle(-165, 0, 330, h)
    c.clip()
    text(c, str(o["judul"]), 0, 90, 76, "#D9432F")
    line(c, [(-130, 104), (130, 104)], "#D9432F", 7)
    for i, s in enumerate(b):
        y = 176 + i * 84
        line(c, [(-140, y + 16), (140, y + 16)], "#D9C79C", 3)
        text(c, str(s), -132, y, min(o["ukuran"], o["ukuran"] * 266 / lebar_teks(c, str(s), o["ukuran"])), "#2B3450", rata="l")
    c.restore()
    if o["turun"] < 1:
        box(c, -172, h - 26, 344, 40, "#E9D9B4", 18)
    el(c, 0, 4, 11, 11, "#3F7FBF")
