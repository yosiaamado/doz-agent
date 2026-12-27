from engine.gambar import *

OPSI = dict(dari=0, ke=1000000, jadi=1, awalan="", akhiran="", keterangan="", ukuran=120, warna="#FFE08A", tepi="#3A2748")


def gambar(c, t, o):
    n = round(lerp(o["dari"], o["ke"], cl(o["jadi"])))
    s = f"{o['awalan']}{n:,}".replace(",", ".") + str(o["akhiran"])
    w = text(c, s, 0, 0, o["ukuran"], o["warna"], tepi=o["tepi"], tebal_tepi=20)
    bawah = .2 * o["ukuran"]
    if o["keterangan"]:
        w = max(w, text(c, str(o["keterangan"]), 0, o["ukuran"] * .62, o["ukuran"] * .42, "#FFF9EC", tepi=o["tepi"], tebal_tepi=13))
        bawah = .75 * o["ukuran"]
    o["_catat"]("angka", -w / 2, -.8 * o["ukuran"], w / 2, bawah)
