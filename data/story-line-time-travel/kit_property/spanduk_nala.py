from engine.gambar import *

OPSI = dict(atas="SELAMAT DATANG,", bawah="NALA", lebar=760, tinggi=216, tali=70, turun=0, lepas=False)


def gambar(c, t, o):
    """Hand-painted cloth banner tied to the eaves with two strings. Origin: the middle of its upper edge."""
    w, h, s = o["lebar"], o["tinggi"], 4 * sin(o["_t"] * 1.5)
    r = o["turun"] * 110
    for q in (-1, 1):
        if q > 0 and o["lepas"]:
            line(c, [(w / 2 - 12, 12 + r), (w / 2 + 22, 58 + r), (w / 2 + 6, 104 + r)], "#5E4636", 6)
            continue
        if q > 0 and r:
            line(c, [(w / 2 - 12, 12 + r), (w / 2 - 2, -o["tali"])], "#5E4636", 6)
            el(c, w / 2 - 2, -o["tali"], 9, 9, "#5E4636")
            continue
        line(c, [(q * (w / 2 - 12), 12), (q * (w / 2 - 2), -o["tali"])], "#5E4636", 6)
        el(c, q * (w / 2 - 2), -o["tali"], 9, 9, "#5E4636")
    c.save()
    c.transform(cr.Matrix(1, r / w, 0, 1, 0, r / 2))
    c.new_path()
    c.move_to(-w / 2, 0)
    c.curve_to(-w * .2, 12 + s, w * .2, 12 - s, w / 2, 0)
    c.line_to(w / 2, h)
    c.curve_to(w * .2, h + 14 - s, -w * .2, h + 14 + s, -w / 2, h)
    c.close_path()
    c.save()
    c.translate(5, 9)
    col(c, "#000000", .16)
    c.append_path(c.copy_path())
    c.restore()
    col(c, "#FFD84D")
    c.fill()
    for q in (-1, 1):
        el(c, q * (w / 2 - 12), 12, 8, 8, "#C98F2B")
    text(c, str(o["atas"]), 0, 66, min(58, 58 * (w - 90) / lebar_teks(c, str(o["atas"]), 58)), "#3B2747")
    uk = min(150, 150 * (w - 300) / lebar_teks(c, str(o["bawah"]), 150))
    text(c, str(o["bawah"]), 0, 68 + (h - 68) / 2 + uk * .37, uk, "#D9432F")
    for q in (-1, 1):  # a flower on each side, painted by her uncle
        x, y = q * (w / 2 - 78), 142 + 2 * q
        for k in range(5):
            el(c, x + 23 * cos(k * 1.257 + .3), y + 23 * sin(k * 1.257 + .3), 17, 17, "#F58FB0")
        el(c, x, y, 14, 14, "#FFF9EC")
    c.restore()
