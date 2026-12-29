from engine.gambar import *

OPSI = dict(uang=0, nilai="50.000", debu=0, debu_x=0, jari="", warna="#7A4B34", gelap="#5A3525")


def gambar(c, t, o):
    """An open wallet seen from the front: back flap, notes, front flap. Origin: its middle; 260 x 170."""
    a, b = o["warna"], o["gelap"]
    box(c, -124, -92, 256, 180, "#000000", 18, .16)
    box(c, -130, -98, 260, 100, b, 16)  # back flap, inside
    box(c, -116, -84, 232, 80, "#3F2419", 10)
    if o["uang"] > 0:
        for i, (x, r) in enumerate(((-14, -.05), (12, .06))):
            c.save()
            c.translate(x, -62 - 44 * o["uang"] + i * 12)
            c.rotate(r)
            box(c, -102, -34, 204, 104, "#4E9A6B" if i else "#3B7F56", 8)
            box(c, -92, -24, 184, 84, "#DDF0DF", 5, .5)
            if i:
                text(c, str(o["nilai"]), 0, 10, 40, "#1F5B3A")
            c.restore()
    c.new_path()  # front flap, lower in the middle so that we see what is in it
    c.move_to(-130, -34)
    c.curve_to(-60, -14, 60, -14, 130, -34)
    c.line_to(130, 70)
    c.curve_to(130, 82, 122, 88, 112, 88)
    c.line_to(-112, 88)
    c.curve_to(-122, 88, -130, 82, -130, 70)
    c.close_path()
    col(c, a)
    c.fill()
    for y in (74,):
        for i in range(14):
            line(c, [(-112 + i * 17, y), (-104 + i * 17, y)], "#A8714F", 3)
    line(c, [(0, -18), (0, 86)], b, 5, .7)
    if o["debu"] > 0:  # nothing in it but a moth
        u = o["debu"]
        x, y = o["debu_x"] + 30 + 70 * sin(o["_t"] * 2.4), -120 - 70 * u + 12 * sin(o["_t"] * 5)
        k = abs(sin(o["_t"] * 16))
        for q in (-1, 1):
            el(c, x + q * 13 * (.4 + .6 * k), y, 14 * (.4 + .6 * k), 18, "#B9A98C", min(1, u * 3))
        line(c, [(x, y - 13), (x, y + 13)], "#6B5A46", 7, min(1, u * 3))
    if o["jari"]:
        for q in (-1, 1):
            el(c, q * 148, 34, 34, 44, o["jari"])
            for i in range(3):
                line(c, [(q * 146, 10 + i * 26), (q * 98, 12 + i * 25)], o["jari"], 24)
