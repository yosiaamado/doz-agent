from engine.gambar import *

OPSI = dict(lepas=0, jari="", judul="DICARI", teks="YANG BISA\nBIKIN KOPI")


def gambar(c, t, o):
    """The note on the shop window. Origin: its middle; 300 x 340."""
    box(c, -146, -162, 300, 340, "#000000", 6, .16)
    box(c, -150, -170, 300, 340, "#FFF9EC", 6)
    box(c, -150, -170, 300, 96, "#D9432F", 6)
    text(c, str(o["judul"]), 0, -100, min(68, 68 * 268 / lebar_teks(c, str(o["judul"]), 68)), "#FFF9EC")
    baris = str(o["teks"]).split("\n")
    for i, s in enumerate(baris):
        text(c, s, 0, 4 + i * 62, min(50, 50 * 268 / lebar_teks(c, s, 50)), "#2B3450")
    box(c, -60, 112, 120, 9, "#8A4B2E", 4)
    if o["lepas"] < .5:
        for q in (-1, 1):
            c.save()
            c.translate(q * 128, -162)
            c.rotate(q * .7)
            box(c, -42, -14, 84, 28, "#F0D9A0", 3, .9)
            c.restore()
    if o["jari"]:
        for i in range(4):
            line(c, [(172, 34 + i * 30), (118 + (i % 3 == 1) * -8, 28 + i * 30)], o["jari"], 27)
        el(c, 180, 80, 40, 66, o["jari"])
    o["_catat"]("lowongan", -150, -170, 150, 170)
