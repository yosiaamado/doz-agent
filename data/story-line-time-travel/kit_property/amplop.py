from engine.gambar import *

OPSI = dict(judul="PERIZINAN", dari="DARI PEMERINTAH", buka=0, cap=1, jari="")


def gambar(c, t, o):
    """Official brown envelope, its subject in capitals and a round seal. Origin: its middle; 480 x 320."""
    if o["buka"] > 0:  # the letter comes out at the top
        y = -150 - 150 * o["buka"]
        box(c, -200, y, 400, 300, "#FFFDF6", 6)
        for i in range(4):
            box(c, -160, y + 40 + i * 30, 320 - (i == 3) * 120, 10, "#CFC4B4", 5)
    box(c, -232, -150, 480, 324, "#000000", 10, .18)
    box(c, -240, -160, 480, 320, "#D9B27C", 10)
    poly(c, [(-240, -154), (240, -154), (0, -38)], "#C99E64")
    line(c, [(-236, -152), (0, -38), (236, -152)], "#A97F48", 5)
    box(c, -204, -44, 408, 112, "#FFFDF6", 8)
    s = str(o["judul"])
    text(c, s, 0, 34, min(66, 66 * 372 / lebar_teks(c, s, 66)), "#A8322C")
    text(c, str(o["dari"]), -212, 122, 28, "#5A3A1E", rata="l")
    if o["cap"] > 0:
        c.save()
        c.translate(176, 100)
        c.rotate(-.16)
        for r, w in ((50, 7), (37, 3)):
            c.new_path()
            c.arc(0, 0, r, 0, 2 * pi)
            garis(c, "#2F5FA8", w, o["cap"])
        bintang(c, 0, 0, 25, "#2F5FA8")
        c.restore()
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 254, 6 + i * 30), (q * (208 - (i % 3 == 1) * 8), 2 + i * 30)], o["jari"], 28)
