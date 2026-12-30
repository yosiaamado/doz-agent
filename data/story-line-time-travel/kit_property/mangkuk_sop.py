from engine.gambar import *

OPSI = dict(uap=1, jari="", sendok=True, habis=0)


def gambar(c, t, o):
    """One ordinary bowl of clear vegetable soup: carrots, cabbage, a piece of chicken. Origin: its middle; 330 wide, its foot 136 lower."""
    if o["uap"]:
        for i in range(4):
            u = (o["_t"] * .42 + i / 4) % 1
            el(c, -84 + i * 56 + 16 * sin(u * 6 + i * 2), -80 - u * 130, 20 + 18 * u, 24 + 14 * u, "#FFFFFF", .5 * (1 - u) * min(1, u * 5) * o["uap"])
    if o["sendok"]:
        line(c, [(112, -52), (196, -160)], "#B9BDC8", 15)
    el(c, 0, -34, 165, 50, "#D8E4E8")
    el(c, 0, -32, 150, 40, "#F0D48A")
    el(c, 0, -30, 132, 30, "#F6E1A6")
    for x, y in ((-92, -40), (40, -52), (92, -26), (-28, -18)):
        el(c, x, y, 25, 17, "#D9702B")
        el(c, x, y - 3, 23, 15, "#F28B3C")
        el(c, x, y - 3, 10, 6, "#F7AE6B")
    for x, y in ((-46, -50), (12, -32), (70, -44)):
        el(c, x, y, 32, 15, "#BFDD93")
        line(c, [(x - 20, y + 2), (x + 18, y - 4)], "#93BF67", 5)
    box(c, -24, -66, 60, 30, "#E3B98A", 14)
    for x, y in ((-112, -22), (-64, -20), (52, -20), (110, -40)):
        line(c, [(x - 7, y), (x + 7, y - 4)], "#4FA35B", 7)
    c.new_path()
    c.move_to(-165, -30)
    c.curve_to(-120, 22, 120, 22, 165, -30)
    c.curve_to(160, 72, 92, 122, 62, 126)
    c.line_to(-62, 126)
    c.curve_to(-92, 122, -160, 72, -165, -30)
    c.close_path()
    col(c, "#FFFDF6")
    c.fill_preserve()
    c.save()
    c.clip()
    el(c, 170, 40, 78, 110, "#C9D5DA", .55)
    c.restore()
    c.new_path()
    c.move_to(-158, 6)
    c.curve_to(-110, 58, 110, 58, 158, 6)
    garis(c, "#3F8FBF", 11)
    box(c, -58, 120, 116, 16, "#D8E4E8", 6)
    if o["jari"]:
        for q in (-1, 1):
            el(c, q * 160, 52, 36, 42, o["jari"])
            for i in range(3):
                line(c, [(q * 156, 32 + i * 25), (q * 104, 40 + i * 24)], o["jari"], 24)
