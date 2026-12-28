from engine.gambar import *

OPSI = dict(judul="STARTUP LOKAL\nJADI RAKSASA", tahun="2018", nama="KABAR KOTA", jari="")


def gambar(c, t, o):
    box(c, -302, -372, 620, 770, "#000000", 4, .16)
    box(c, -310, -385, 620, 770, "#F4EEDF", 4)
    text(c, str(o["nama"]), 0, -308, 62, TINTA)
    box(c, -280, -288, 560, 5, TINTA)
    text(c, f"Edisi {o['tahun']}", 0, -250, 28, "#6B5E58")
    box(c, -280, -236, 560, 5, TINTA)
    baris = str(o["judul"]).split("\n")
    uk = min(66, *(66 * 550 / max(1, lebar_teks(c, s, 66)) for s in baris)) if baris else 66
    for i, s in enumerate(baris):
        text(c, s, 0, -166 + i * uk * 1.1, uk, TINTA)
    y = -166 + (len(baris) - 1) * uk * 1.1 + 34
    box(c, -280, y, 330, 230, "#C9BFAE", 4)
    c.save()
    c.translate(-115, y + 115)
    o["_isi"](c)
    c.restore()
    for i in range(int((372 - y) / 26)):
        Y = y + i * 26
        if Y > y + 236:
            box(c, -280, Y, 330, 9, "#BDB3A4", 4)
        box(c, 76, Y, 204 if i % 5 != 4 else 120, 9, "#BDB3A4", 4)
    if o["jari"]:  # the reader's fingers, on the side we see
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 318, -70 + i * 52), (q * (250 - (i % 3 == 1) * 14), -76 + i * 52)], o["jari"], 46)
