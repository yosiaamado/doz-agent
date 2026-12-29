from engine.gambar import *

OPSI = dict(buka=0)


def bentuk(c, buka=0):
    """Dark visor in head units (head centre at the origin): 0 closed over the face, 1 pushed up on the forehead."""
    u = cl(buka)
    y0, y1 = lerp(-50, -104, u), lerp(66, -58, u)
    w0, w1 = lerp(88, 92, u), lerp(82, 98, u)
    c.new_path()
    c.move_to(-w0, y0 + 20)
    c.curve_to(-60, y0 - 16, 60, y0 - 16, w0, y0 + 20)
    c.curve_to(w1 + 12, (y0 + y1) / 2, w1 + 4, y1 - 12, w1 - 10, y1)
    c.curve_to(40, y1 + 20, -40, y1 + 20, -w1 + 10, y1)
    c.curve_to(-w1 - 4, y1 - 12, -w1 - 12, (y0 + y1) / 2, -w0, y0 + 20)
    c.close_path()
    col(c, "#1D1B2A")
    c.fill_preserve()
    c.save()
    c.clip()
    poly(c, [(-74, y0 - 20), (-34, y0 - 20), (-62, y1 + 30), (-102, y1 + 30)], "#FFFFFF", .16)
    poly(c, [(-22, y0 - 20), (-10, y0 - 20), (-38, y1 + 30), (-50, y1 + 30)], "#FFFFFF", .16)
    c.restore()
    for q in (-1, 1):
        el(c, q * 97, -8, 10, 10, "#8D93A8")


def gambar(c, t, o):
    bentuk(c, o["buka"])
