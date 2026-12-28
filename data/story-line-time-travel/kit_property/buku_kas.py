from engine.gambar import *

OPSI = dict(terbuka=False, baris=[["Masuk", "0"], ["Keluar", "2.000.000"]], centang=0, jari="", warna="#2E8453", gelap="#226440")


def gambar(c, t, o):
    """Account book: green cover, or open at a page with two columns. Origin: its middle, about 300 x 380 closed."""
    if o["terbuka"]:
        box(c, -300, -190, 612, 392, "#000000", 14, .16)
        box(c, -306, -200, 612, 392, o["warna"], 14)
        for s in (-1, 1):
            box(c, -292 if s < 0 else 2, -188, 290, 368, "#FFF9EC", 6)
            for i in range(8):
                x = -280 if s < 0 else 14
                line(c, [(x, -110 + i * 38), (x + 266, -110 + i * 38)], "#BFD3E6", 3)
        line(c, [(0, -188), (0, 180)], "#C9BFA8", 5)
        for i, (a, b) in enumerate(o["baris"]):
            text(c, str(a), -274, -122 + i * 76, 44, "#2B3450", rata="l")
            if o["centang"] and str(b) == "":  # a tick for every day this one paid something in
                for j in range(int(o["centang"])):
                    X, Y = 30 + j % 6 * 44, -134 + i * 76 + j // 6 * 46
                    line(c, [(X - 12, Y - 4), (X - 3, Y + 9), (X + 15, Y - 16)], "#2E8453", 9)
                continue
            text(c, str(b), 16, -122 + i * 76, min(50, 50 * 262 / lebar_teks(c, str(b), 50)), "#D9432F", rata="l")
    else:
        box(c, -142, -178, 300, 380, "#000000", 14, .16)
        box(c, -138, -184, 288, 372, "#FFF9EC", 10)
        box(c, -150, -190, 300, 380, o["warna"], 14)
        box(c, -150, -190, 40, 380, o["gelap"], 14)
        box(c, -84, -124, 206, 112, "#FFF9EC", 10)
        text(c, "KAS", 19, -48, 76, "#2B3450")
        for i in range(2):
            box(c, -84, 40 + i * 30, 150 - i * 50, 10, "#FFE08A", 5, .8)
    if o["jari"]:
        w = 306 if o["terbuka"] else 150
        for s in (-1, 1):
            for i in range(4):
                line(c, [(s * (w + 12), 70 + i * 28), (s * (w - 48 + (i % 3 == 1) * 8), 64 + i * 28)], o["jari"], 26)
