from engine.gambar import *

OPSI = dict(warna="#23202C", celana="#474D5E", kilap=1, panjang=70)


def gambar(c, t, o):
    """A pair of polished leather shoes seen from the front, trouser ends above. Origin: the floor between them."""
    for q in (-1, 1):
        c.save()
        c.translate(q * 58, 0)
        c.scale(q, 1)
        el(c, 4, 3, 62, 11, "#000000", .22)
        if o["panjang"]:
            box(c, -30, -58 - o["panjang"], 64, o["panjang"] + 8, o["celana"], 0)
            poly(c, [(-38, -62), (42, -62), (46, -40), (-40, -40)], o["celana"])
            line(c, [(2, -58 - o["panjang"]), (3, -44)], "#000000", 4, .16)
        c.new_path()  # upper and toe cap
        c.move_to(-40, -4)
        c.curve_to(-46, -40, -28, -58, 2, -58)
        c.curve_to(34, -58, 54, -36, 54, -4)
        c.close_path()
        col(c, o["warna"])
        c.fill()
        for i in range(2):
            line(c, [(-14, -48 + i * 11), (20, -48 + i * 11)], "#6B6478", 4)
        c.new_path()
        c.move_to(-37, -18)
        c.curve_to(-16, -34, 30, -34, 51, -18)
        garis(c, "#4A4456", 4)
        box(c, -45, -8, 104, 13, "#120F18", 6)
        el(c, -10, -18, 15, 5, "#FFFFFF", .85 * o["kilap"])
        el(c, 14, -16, 5, 4, "#FFFFFF", .7 * o["kilap"])
        c.restore()
    if o["kilap"] > 0:  # a glint that travels: they are very clean
        u = (o["_t"] * .9) % 1.6
        for x, y, m in ((-104, -66, 0), (92, -78, .55)):
            r = 24 * o["kilap"] * max(0, sin(cl((u - m) / .7) * pi))
            if r > 1:
                poly(c, [(x, y - r), (x + r * .2, y - r * .2), (x + r, y), (x + r * .2, y + r * .2), (x, y + r),
                         (x - r * .2, y + r * .2), (x - r, y), (x - r * .2, y - r * .2)], "#FFFFFF")
