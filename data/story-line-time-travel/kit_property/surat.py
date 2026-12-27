from engine.gambar import *

OPSI = dict(judul="LAMARAN KERJA", cap="DITOLAK", capnya=1, warna="")


def gambar(c, t, o):
    box(c, -193, -262, 400, 540, "#000000", 8, .15)
    box(c, -200, -270, 400, 540, "#FFF9EC", 8)
    text(c, str(o["judul"]), 0, -200, 36, TINTA)
    for i in range(9):
        box(c, -160, -156 + i * 38, 320 if i % 4 != 3 else 190, 10, "#CFC4B4", 5)
    if o["capnya"] > 0:
        w = o["warna"] or ("#2E8453" if str(o["cap"]).upper() in ("DITERIMA", "LUNAS", "SAH") else "#D9432F")
        c.save()
        c.rotate(-.22)
        k = 1 + 1.6 * (1 - o["capnya"])
        c.scale(k, k)
        l = lebar_teks(c, str(o["cap"]), 62) + 44
        rr(c, -l / 2, -52, l, 92, 14)
        c.set_line_width(9)
        col(c, w, o["capnya"])
        c.stroke()
        text(c, str(o["cap"]), 0, 16, 62, w, a=o["capnya"])
        c.restore()
