from engine.gambar import *

OPSI = dict(jenis="gelas", asap=True, kosong=False, gagang="kanan")


def gambar(c, t, o):
    if o["asap"]:
        for i in (-1, 1):
            titik = [(i * 13 + 8 * sin(o["_t"] * 2.4 + j * .8 + i), -96 - j * 11) for j in range(7)]
            line(c, titik, "#FFFFFF", 7, .55)
    if o["jenis"] in ("gelas", "teh"):
        poly(c, [(-34, -84), (34, -84), (27, 0), (-27, 0)], "#DCEBF0")
        poly(c, [(-31, -66), (31, -66), (26, -5), (-26, -5)], "#D98A2B" if o["jenis"] == "teh" else "#5A3525")
        el(c, 0, 1, 50, 9, "#F4EEDF")
    else:
        c.new_path()
        kiri = o["gagang"] == "kiri"
        c.arc(-38 if kiri else 38, -44, 20, *((pi / 2, pi * 1.5) if kiri else (-pi / 2, pi / 2)))
        garis(c, "#D9432F", 11)
        box(c, -40, -84, 80, 84, "#D9432F", 12)
        el(c, 0, -80, 36, 9, "#8E241F" if o["kosong"] else "#5A3525")
