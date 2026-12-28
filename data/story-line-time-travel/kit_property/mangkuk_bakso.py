from engine.gambar import *

OPSI = dict(uap=1, jari="", sendok=True)


def gambar(c, t, o):
    """A bowl of bakso: white bowl with a red rooster stripe, five meatballs, noodles, steam. Origin: its middle; 330 wide."""
    if o["uap"]:
        for i in range(4):
            u = (o["_t"] * .42 + i / 4) % 1
            el(c, -84 + i * 56 + 16 * sin(u * 6 + i * 2), -92 - u * 150, 20 + 18 * u, 24 + 14 * u, "#FFFFFF", .55 * (1 - u) * min(1, u * 5) * o["uap"])
    if o["sendok"]:
        line(c, [(112, -60), (198, -168)], "#B9BDC8", 15)
    el(c, 0, -34, 165, 50, "#E4DCC8")
    el(c, 0, -32, 150, 40, "#D99A4E")
    for i in range(5):
        c.new_path()
        c.arc(-70 + i * 34, -26, 30, pi * 1.05, pi * 1.8)
        garis(c, "#F6DC8B", 8)
    for x, y, r in ((-86, -44, 32), (72, -46, 34), (-30, -60, 36), (30, -34, 38), (-52, -24, 31)):
        el(c, x, y, r, r * .94, "#9C6B4E")
        el(c, x - 3, y - 3, r * .88, r * .8, "#B98A6A")
        el(c, x - r * .34, y - r * .4, r * .24, r * .16, "#FFFFFF", .55)
    for x, y in ((-100, -22), (0, -14), (96, -24), (56, -72), (-8, -84)):
        line(c, [(x - 7, y), (x + 7, y - 4)], "#4FA35B", 8)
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
    el(c, 170, 40, 78, 110, "#D8CDB8", .55)
    c.restore()
    c.new_path()
    c.move_to(-158, 6)
    c.curve_to(-110, 58, 110, 58, 158, 6)
    garis(c, "#D9432F", 11)
    box(c, -58, 120, 116, 16, "#E4DCC8", 6)
    if o["jari"]:
        for q in (-1, 1):
            el(c, q * 160, 52, 36, 42, o["jari"])
            for i in range(3):
                line(c, [(q * 156, 32 + i * 25), (q * 104, 40 + i * 24)], o["jari"], 24)
