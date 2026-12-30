from engine.gambar import *

OPSI = dict(tutup=0, jari="", teks="UNDANGAN")


def gambar(c, t, o):
    """Open box full of wedding invitations nobody got. Origin: the middle of its front; 300 x 190."""
    u = o["tutup"]
    if u < 1:
        for q in (-1, 1):  # flaps standing open
            poly(c, [(q * 150, -84), (q * (212 - 62 * u), -84 - 70 * (1 - u)), (q * (150 - 60 * u), -150 * (1 - u) - 88), (q * 120, -88)], "#A97C50")
        for i in range(8):
            h = 46 * (1 - u)
            box(c, -132 + i * 33, -88 - h - (i % 3) * 6 * (1 - u), 28, h + 30, ("#F6E7C4", "#FFF3DB")[i % 2], 3)
            box(c, -132 + i * 33, -88 - h - (i % 3) * 6 * (1 - u), 28, 9, "#C98F2B", 3)
    box(c, -150, -90, 300, 184, "#C99A6A", 8)
    if u > 0:
        box(c, -154, -98, 308, 26 * u, "#B98A5C", 6)
    box(c, -20, -90, 40, 184, "#DDB98A", 0, .55)
    w = lebar_teks(c, str(o["teks"]), 38)
    box(c, -w / 2 - 16, -22, w + 32, 58, "#FFF9EC", 8)
    text(c, str(o["teks"]), 0, 20, 38, "#7A2B3C")
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 164, -4 + i * 24), (q * 126, -6 + i * 24)], o["jari"], 23)
