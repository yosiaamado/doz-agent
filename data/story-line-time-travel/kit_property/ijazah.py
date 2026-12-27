from engine.gambar import *

OPSI = dict(nama="Arga", jurusan="Teknik Informatika", tahun="2015", gulung=False)


def gambar(c, t, o):
    if o["gulung"]:
        box(c, -92, -22, 184, 44, "#FFF3DB", 20)
        el(c, 88, 0, 12, 22, "#E0CDA4")
        box(c, -15, -25, 30, 50, "#D9432F", 5)
        return
    box(c, -302, -202, 620, 430, "#000000", 10, .15)
    box(c, -310, -215, 620, 430, "#8E5836", 10)
    box(c, -288, -193, 576, 386, "#FFF9EC", 4)
    rr(c, -272, -177, 544, 354, 4)
    c.set_line_width(5)
    col(c, "#F0B429")
    c.stroke()
    text(c, "IJAZAH", 0, -98, 64, "#3F5E8C")
    text(c, str(o["nama"]), 0, -14, 58, TINTA)
    line(c, [(-170, 6), (170, 6)], "#CFC4B4", 4)
    text(c, str(o["jurusan"]), 0, 54, 33, "#6B4A3A")
    text(c, str(o["tahun"]), 0, 98, 31, "#6B4A3A")
    for q in (-1, 1):
        poly(c, [(200, 120), (200 + q * 30, 172), (200 + q * 6, 162)], "#D9432F")
    bintang(c, 200, 112, 44, "#F0B429")
