from engine.gambar import *

OPSI = dict(nyata=1, teks="KANTOR", lantai=5)


def _putus(c, p, w):
    """Dashed outline of a closed shape."""
    c.save()
    c.new_path()
    for q in p:
        c.line_to(*q)
    c.close_path()
    c.set_dash([26, 20])
    garis(c, "#6E7690", w)
    c.restore()


def gambar(c, t, o):
    """An office block with a lift shaft down the middle. Origin: the middle of its foot; 420 wide, 620 high."""
    n, u = int(o["lantai"]), o["nyata"]
    if u < 1:
        a = 1 - u
        c.push_group()
        _putus(c, [(-210, 0), (-210, -540), (210, -540), (210, 0)], 9)
        _putus(c, [(-120, -548), (-120, -620), (120, -620), (120, -548)], 7)
        for i in range(n):
            for q in (-1, 1):
                x, y = q * 142 - 44, -500 + i * 100
                _putus(c, [(x, y), (x + 88, y), (x + 88, y + 56), (x, y + 56)], 5)
        c.pop_group_to_source()
        c.paint_with_alpha(a)
    if u > 0:
        c.push_group()
        box(c, -200, -532, 424, 532, "#000000", 10, .14)
        box(c, -210, -540, 420, 540, "#8FA6C4", 10)
        box(c, 150, -540, 60, 540, "#000000", 0, .08)
        box(c, -130, -624, 260, 92, "#24304F", 12)
        w = lebar_teks(c, str(o["teks"]), 58)
        text(c, str(o["teks"]), 0, -558, min(58, 58 * 220 / max(1, w)), "#FFF9EC")
        for i in range(n):
            for q in (-1, 1):
                x, y = q * 142 - 44, -500 + i * 100
                box(c, x, y, 88, 56, "#FFE08A" if (i * 2 + q) % 3 else "#DCEBF0", 5)
                box(c, x + 41, y, 6, 56, "#8FA6C4")
        box(c, -62, -510, 124, 510, "#4A5070", 6)
        c.pop_group_to_source()
        c.paint_with_alpha(u)
    o["_isi"](c)
