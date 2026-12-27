from engine.gambar import *

OPSI = {}


def langit(c):
    grad(c, 0, -100, 0, 1000, [(0, "#4A3F78"), (.45, "#D9688A"), (.75, "#FFA766"), (1, "#FFE0A0")])
    penuh(c)
    glow(c, 960, 860, 700, "#FFF3C4", .8)
    el(c, 960, 850, 120, 120, "#FFF6D8")
    for x, y, k in ((200, 430, 1.6), (1450, 360, 1.3), (760, 620, 1.1), (500, -140, 1.5)):
        awan(c, x, y, k, 4, 70, 16, 70, 20, "#FFC79A", .55)


def bukit(c):
    c.new_path()
    c.move_to(-600, 980)
    c.line_to(-400, 960)
    c.curve_to(300, 760, 800, 800, 1100, 900)
    c.curve_to(1500, 960, 1900, 860, 2400, 900)
    c.line_to(2600, 1900)
    c.line_to(-600, 1900)
    c.close_path()
    col(c, "#3A2748")
    c.fill()


def lapis(o):
    return [dict(gambar=langit, paralaks=.6), dict(gambar=bukit)]
