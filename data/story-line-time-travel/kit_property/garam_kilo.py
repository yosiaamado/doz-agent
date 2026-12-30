from engine.gambar import *

OPSI = dict(tulisan="1 KG")


def gambar(c, t, o):
    """A bag with a whole kilo of kitchen salt, for one bowl of soup. Origin: the middle of its underside; 300 wide, 400 high."""
    el(c, 0, 0, 168, 16, "#000000", .18)
    c.new_path()
    c.move_to(-140, -6)
    c.curve_to(-162, -120, -150, -250, -128, -330)
    c.line_to(-140, -396)
    for i in range(8):
        c.line_to(-140 + i * 40 + 20, -384)
        c.line_to(-140 + (i + 1) * 40 if i < 7 else 140, -396)
    c.line_to(128, -330)
    c.curve_to(150, -250, 162, -120, 140, -6)
    c.curve_to(80, 6, -80, 6, -140, -6)
    c.close_path()
    col(c, "#FDFEFF")
    c.fill_preserve()
    c.save()
    c.clip()
    box(c, 96, -420, 90, 430, "#CBD9E4", 0, .7)
    box(c, -200, -340, 400, 12, "#CBD9E4")
    box(c, -200, -286, 400, 200, "#2F6FB5")
    box(c, 96, -286, 90, 200, "#245A95")
    r = random.Random(3)
    for i in range(46):
        el(c, -130 + r.random() * 260, -78 + r.random() * 70, 4, 4, "#B9CAD8")
    c.restore()
    text(c, "GARAM", 0, -216, 70, "#FFF9EC")
    text(c, str(o["tulisan"]), 0, -112, 100, "#FFD84D")
