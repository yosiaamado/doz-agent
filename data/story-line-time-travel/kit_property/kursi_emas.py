from engine.gambar import *

OPSI = dict(warna="#B8323F", gelap="#93262F", sorot=0)
EMAS, EMAS2 = "#E3B65A", "#B98A35"


def gambar(c, t, o):
    """Golden wedding chair with a red cushion, seen from the front. Origin: the middle of its seat, where a hip goes; the floor is 226 lower."""
    if o["sorot"] > 0:
        glow(c, 0, -60, 420, "#FFE9A8", .75 * o["sorot"])
    el(c, 0, 226, 150, 15, "#000000", .18)
    for q in (-1, 1):  # legs
        line(c, [(q * 100, 30), (q * 112, 130), (q * 102, 216)], EMAS2, 24)
        el(c, q * 102, 218, 17, 11, EMAS)
    # back
    c.new_path()
    c.move_to(-112, 10)
    c.line_to(-124, -210)
    c.curve_to(-122, -286, -56, -262, -44, -300)
    c.curve_to(-24, -344, 24, -344, 44, -300)
    c.curve_to(56, -262, 122, -286, 124, -210)
    c.line_to(112, 10)
    c.close_path()
    col(c, EMAS2)
    c.fill_preserve()
    garis(c, EMAS, 14)
    c.new_path()
    c.move_to(-82, 0)
    c.line_to(-92, -196)
    c.curve_to(-88, -240, -50, -238, 0, -266)
    c.curve_to(50, -238, 88, -240, 92, -196)
    c.line_to(82, 0)
    c.close_path()
    col(c, o["warna"])
    c.fill()
    for j, n in enumerate((2, 3, 2)):  # buttons in the cushion
        for i in range(n):
            el(c, (i - (n - 1) / 2) * 58, -196 + j * 58, 7, 7, EMAS)
    el(c, 0, -304, 15, 15, "#FFF3DB")
    el(c, 0, -304, 8, 8, "#D9432F")
    # armrests and seat
    for q in (-1, 1):
        line(c, [(q * 126, -74), (q * 132, -8)], EMAS2, 22)
        line(c, [(q * 104, -84), (q * 136, -78)], EMAS, 28)
    box(c, -118, -22, 236, 46, o["warna"], 20)
    box(c, -118, 6, 236, 20, o["gelap"], 10)
    box(c, -130, 20, 260, 32, EMAS, 12)
    for i in range(5):
        el(c, -88 + i * 44, 36, 6, 6, EMAS2)
