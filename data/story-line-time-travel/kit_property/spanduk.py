from engine.gambar import *

OPSI = dict(teks="GRATIS", lebar=620, tinggi=140, warna="#FFD84D", warna2="#C4302B")


def gambar(c, t, o):
    """Cloth banner on two strings. Origin: the middle of its upper edge."""
    w, h, s = o["lebar"], o["tinggi"], 5 * sin(o["_t"] * 1.7)
    for q in (-1, 1):
        line(c, [(q * w / 2, 6), (q * (w / 2 + 60), -46)], "#5E4636", 6)
    c.new_path()
    c.move_to(-w / 2, 0)
    c.curve_to(-w * .2, 16 + s, w * .2, 16 - s, w / 2, 0)
    c.line_to(w / 2, h)
    c.curve_to(w * .2, h + 18 - s, -w * .2, h + 18 + s, -w / 2, h)
    c.close_path()
    col(c, o["warna"])
    c.fill()
    for q in (-1, 1):
        box(c, q * (w / 2 - 14) - 10, 4, 20, h - 6, "#000000", 0, .1)
    uk = min(h * .82, h * .82 * (w - 90) / lebar_teks(c, str(o["teks"]), h * .82))
    text(c, str(o["teks"]), 0, h / 2 + 8 + uk * .35, uk, o["warna2"])
