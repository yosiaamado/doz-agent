from engine.gambar import *

OPSI = dict(bagian="belakang", selimut="#8FC7D8", gelap="#6FA8BC")


def gambar(c, t, o):
    """Hospital bed seen from its foot: `belakang` the headboard and pillow, `depan` the blanket. Origin: the hip of whoever sits up in it."""
    if o["bagian"] == "belakang":
        box(c, -190, -330, 380, 420, "#C9D3DA", 34)
        box(c, -164, -304, 328, 380, "#EAF0F3", 24)
        box(c, -142, -286, 284, 210, "#FFFFFF", 60)
        box(c, -142, -120, 284, 40, "#DCE6F2", 20)
        return
    el(c, 0, 286, 240, 16, "#000000", .16)
    for q in (-1, 1):
        box(c, q * 186 - 11, 150, 22, 130, "#A9B4BC", 8)
    c.new_path()
    c.move_to(-176, -34)
    c.curve_to(-120, -58, 120, -58, 176, -34)
    c.line_to(214, 176)
    c.curve_to(120, 204, -120, 204, -214, 176)
    c.close_path()
    col(c, o["selimut"])
    c.fill()
    poly(c, [(-178, -36), (178, -36), (184, 4), (-184, 4)], "#FFFFFF")
    for q in (-1, 1):
        line(c, [(q * 46, 26), (q * 58, 150)], o["gelap"], 12, .8)
    box(c, -222, 164, 444, 36, "#C9D3DA", 14)
