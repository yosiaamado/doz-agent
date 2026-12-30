from engine.gambar import *

OPSI = dict(ganti=0)


def gambar(c, t, o):
    """Banner of the launch: CAK GPT, BIKINAN ARGA SI JENIUS. `ganti` 0 to 1: that strip tears off and WULAN comes in. Origin: the middle of its upper edge; 860 x 400."""
    s = 4 * sin(o["_t"] * 1.6)
    for q in (-1, 1):
        line(c, [(q * 424, 8), (q * 480, -120)], "#8A93A5", 7)
    c.new_path()
    c.move_to(-430, 0)
    c.curve_to(-170, 14 + s, 170, 14 - s, 430, 0)
    c.line_to(430, 400)
    c.curve_to(170, 414 - s, -170, 414 + s, -430, 400)
    c.close_path()
    col(c, "#FFF9EC")
    c.fill()
    box(c, -412, 18, 824, 128, "#2F7F77", 8)
    text(c, "CAK GPT", 0, 126, 116, "#FFD84D")
    text(c, "BIKINAN", 0, 212, 56, "#24304F")
    u = o["ganti"]
    if u < .55:  # the strip with his name lets go on the left, then drops
        a, b = ease(u, 0, .22), ease(u, .2, .55)
        c.save()
        c.translate(390, 236 + 900 * b * b)
        c.rotate(-.34 * a - .5 * b)
        box(c, -776, 4, 776, 142, "#000000", 6, .14)
        box(c, -780, 0, 780, 142, "#D9432F", 6)
        text(c, "ARGA SI JENIUS", -390, 102, 88, "#FFF9EC")
        c.restore()
    if u > .5:
        k = back(u, .55, .3)
        c.save()
        c.translate(0, 307)
        c.scale(max(k, .01), max(k, .01))
        box(c, -330, -76, 660, 152, "#FFD84D", 10)
        text(c, "WULAN", 0, 46, 132, "#7A2E1E")
        c.restore()
