from engine.gambar import *

OPSI = dict(judul="ARGA BATAL NGOMONG", jumlah=87, jari="", sampul=False)


def gambar(c, t, o):
    """Sari's account book with a page she keeps for Arga: a tally of five for every five tries. Origin: its middle; 800 x 980."""
    box(c, -400, -478, 812, 980, "#000000", 20, .18)
    box(c, -410, -490, 820, 980, "#2E8453", 20)
    if o["sampul"]:
        box(c, -410, -490, 90, 980, "#226440", 20)
        return
    box(c, -386, -468, 772, 936, "#FFF9EC", 10)
    for i in range(11):
        line(c, [(-360, -330 + i * 72), (360, -330 + i * 72)], "#BFD3E6", 4)
    text(c, str(o["judul"]), 0, -372, min(72, 72 * 700 / lebar_teks(c, str(o["judul"]), 72)), "#D9432F")
    n = int(o["jumlah"] + 1e-6)
    for k in range(n):
        g, j = divmod(k, 5)
        x, y = -330 + g % 5 * 140, -300 + g // 5 * 128
        m = (k * 37 % 7 - 3)
        if j < 4:
            line(c, [(x + j * 24 + m, y + m), (x + j * 24 - m, y + 88)], "#24304F", 9)
        else:
            line(c, [(x - 16, y + 72 + m), (x + 90, y + 14)], "#24304F", 9)
    text(c, str(n), 0, 420, 190, "#D9432F")
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 440, 150 + i * 62), (q * (366 - (i % 3 == 1) * 14), 142 + i * 62)], o["jari"], 56)
