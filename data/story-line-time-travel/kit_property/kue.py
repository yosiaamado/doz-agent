from engine.gambar import *

OPSI = dict(teks="SELAMAT!", nyala=1, jari="", asap=0)


def gambar(c, t, o):
    """Party cake with one candle. Origin: the middle under its plate; 420 wide, 400 high with the candle."""
    q = o["_t"]
    el(c, 0, -4, 214, 26, "#C9D3DA")
    el(c, 0, -12, 206, 22, "#FFFFFF")
    c.new_path()
    c.move_to(-172, -196)
    c.line_to(-172, -34)
    c.curve_to(-172, -4, 172, -4, 172, -34)
    c.line_to(172, -196)
    c.close_path()
    col(c, "#F2A7B5")
    c.fill()
    box(c, -172, -96, 344, 16, "#FFF3DB")
    el(c, 0, -198, 172, 34, "#FFF9EC")
    for i in range(9):  # icing running down
        x = -152 + i * 38
        line(c, [(x, -192), (x, -166 + 14 * sin(i * 2.3))], "#FFF9EC", 40)
    for i in range(7):
        a = pi + i * pi / 6
        el(c, 140 * cos(a), -204 - 20 * sin(a) * .3 + (8 if i % 2 else 0), 12, 11, "#D9432F")
    text(c, str(o["teks"]), 0, -40, min(62, 62 * 300 / lebar_teks(c, str(o["teks"]), 62)), "#7A2B3C", tepi="#FFF9EC", tebal_tepi=10)
    box(c, -11, -300, 22, 104, "#6FA8DC", 6)
    for i in range(3):
        line(c, [(-9, -222 - i * 30), (9, -236 - i * 30)], "#FFFFFF", 6)
    line(c, [(0, -300), (0, -312)], TINTA, 4)
    n = o["nyala"]
    if n > 0:
        glow(c, 0, -336, 170, "#FFE08A", .45 * n)
        d = 5 * sin(q * 11) + 3 * sin(q * 17)
        for r, h, w in ((22, 58, "#F5913D"), (13, 36, "#FFE08A")):
            c.new_path()
            c.move_to(d * h / 58, -312 - h * n)
            c.curve_to(r * n, -322 - h * .3, r * n, -306, 0, -306)
            c.curve_to(-r * n, -306, -r * n, -322 - h * .3, d * h / 58, -312 - h * n)
            col(c, w)
            c.fill()
    if o["jari"]:
        for s in (-1, 1):
            for i in range(4):
                line(c, [(s * (206 - i * 22), 14), (s * (200 - i * 22), -10)], o["jari"], 23)
