from engine.gambar import *

OPSI = dict(bentuk="leher", T=206, nama="DITO", kantor="TIKTUK", warna="#D9432F", kulit="#A9714A")


def _kartu(c, o, k):
    c.save()
    c.scale(k, k)
    box(c, -58, -76, 122, 160, "#000000", 14, .16)
    box(c, -61, -80, 122, 160, "#FFFDF6", 14)
    box(c, -61, -80, 122, 44, o["warna"], 14)
    box(c, -61, -54, 122, 18, o["warna"])
    text(c, str(o["kantor"]), 0, -47, min(29, 29 * 104 / lebar_teks(c, str(o["kantor"]), 29)), "#FFF9EC")
    el(c, 0, 0, 24, 24, o["kulit"])
    for i in range(7):
        q = pi + i * pi / 6
        el(c, 21 * cos(q), -8 + 19 * sin(q), 9, 9, TINTA)
    for q in (-1, 1):
        c.new_path()
        c.arc(q * 9, 2, 7, 0, 2 * pi)
        garis(c, "#D9432F", 3)
    text(c, str(o["nama"]), 0, 62, 36, "#24304F")
    c.restore()


def gambar(c, t, o):
    """Dito's TIKTUK staff card. `leher`: round his neck, origin his hip; `taruh`: lying down, origin the card;
    `gantung`: on a nail in the wall, `pegang`: in a hand, the lanyard falls down. Origin the card, 122 x 160."""
    if o["bentuk"] == "leher":
        c.translate(0, -o["T"])
        for q in (-1, 1):
            line(c, [(q * 40, 8), (q * 5, 108)], o["warna"], 9)
        c.translate(0, 142)
        _kartu(c, o, .46)
        return
    if o["bentuk"] == "gantung":  # the lanyard's loop over a nail 200 above the card
        el(c, 5, -198, 15, 15, "#000000", .22)
        for q in (-1, 1):
            line(c, [(q * 7, -200), (q * 24, -140), (q * 5, -76)], o["warna"], 13)
        el(c, 0, -205, 13, 13, "#8A93A5")
        el(c, -3, -209, 5, 5, "#E4E9EF")
        return _kartu(c, o, 1)
    if o["bentuk"] == "pegang":
        c.new_path()
        c.move_to(-6, -76)
        c.curve_to(20, -128, 92, -112, 92, -40)
        c.curve_to(92, 40, 118, 90, 104, 150)
        c.curve_to(94, 190, 66, 176, 72, 130)
        c.curve_to(80, 60, 66, 10, 66, -40)
        c.curve_to(66, -84, 30, -100, 8, -76)
        garis(c, o["warna"], 11)
        return _kartu(c, o, 1)
    c.new_path()
    c.move_to(-8, -78)
    c.curve_to(-60, -190, 190, -170, 150, -60)
    c.curve_to(130, 0, 200, 30, 210, 60)
    garis(c, o["warna"], 13)
    c.new_path()
    c.move_to(8, -78)
    c.curve_to(10, -150, 150, -140, 120, -50)
    garis(c, o["warna"], 13)
    _kartu(c, o, 1)
