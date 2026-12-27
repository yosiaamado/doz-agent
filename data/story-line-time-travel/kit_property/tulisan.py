from engine.gambar import *

OPSI = dict(teks="", ukuran=66, warna="#FFF9EC", tepi="#3A2748", tebal=14)


def gambar(c, t, o):
    baris = str(o["teks"]).split("\n")
    for i, s in enumerate(baris):
        text(c, s, 0, i * o["ukuran"] * 1.25, o["ukuran"], o["warna"], tepi=o["tepi"], tebal_tepi=o["tebal"])
        w = lebar_teks(c, s, o["ukuran"])
        o["_catat"]("tulisan", -w / 2, (i * 1.25 - .8) * o["ukuran"], w / 2, (i * 1.25 + .2) * o["ukuran"])
