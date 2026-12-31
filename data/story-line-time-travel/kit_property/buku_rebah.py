from engine.gambar import *

OPSI = dict(tutup=0, teks="CONTEKAN", warna="#3F6FA8")


def gambar(c, t, o):
    """Arga's notebook lying on a table, open at empty pages; `tutup` turns the right half over and shuts it. Origin: the table top under its spine; 210 wide."""
    u = cl(o["tutup"])
    w = o["warna"]
    poly(c, [(-108, 6), (8, 6), (8, -40), (-92, -40)], "#2B4F7E")
    poly(c, [(-102, 0), (0, 0), (0, -40), (-88, -40)], "#FFFDF6")
    for i in range(3):
        line(c, [(-90 + i * 4, -8 - i * 10), (-8, -8 - i * 10)], "#C9D6E4", 3)
    a = pi * u  # the right half: flat to the right, upright, then on top of the left one
    x, h = 104 * cos(a), 74 * sin(a)
    if u < .98:
        poly(c, [(0, 6), (x * 1.04, 6 - h), (x * .9, -40 - h), (0, -40)], "#2B4F7E")
        if u < .5:
            poly(c, [(0, 0), (x, -h), (x * .86, -40 - h), (0, -40)], "#FFFDF6")
    else:
        poly(c, [(-108, 0), (6, 0), (6, -10), (-108, -10)], "#FFFDF6")
        poly(c, [(-110, -10), (6, -10), (6, -54), (-94, -54)], w)
        box(c, -82, -44, 72, 24, "#FFFDF6", 3)
        text(c, str(o["teks"]), -46, -27, min(17, 17 * 64 / lebar_teks(c, str(o["teks"]), 17)), "#D9432F")
