from engine.gambar import *

OPSI = dict(tempat="polos", bingkai=True, lebar=300, tinggi=340, hati=0, warna="#F3C9B5", pudar=0)
TEMPAT = ("polos", "kantor", "sekolah", "rumah")


def _tempat(c, nama, w, h):
    """The room behind the people, in simple shapes. Floor line at 30% below the middle."""
    y = h * .3
    if nama == "kantor":
        box(c, -w, -h, 2 * w, 2 * h, "#DDE4EA")
        for i in (-1, 0, 1):
            box(c, i * w * .36 - w * .15, -h * .42, w * .3, h * .38, "#8FD3EC", 4)
            box(c, i * w * .36 - w * .15, -h * .16, w * .3, h * .12, "#A9C3D1", 2)
        box(c, -w, y - h * .16, 2 * w, h * .2, "#8A93A5")
        for q in (-1, 1):  # a computer on each side
            box(c, q * w * .37 - w * .11, y - h * .32, w * .22, h * .17, "#23233A", 5)
            box(c, q * w * .37 - w * .09, y - h * .3, w * .18, h * .13, "#6FA8D8", 3)
        box(c, -w, y, 2 * w, h, "#A7B2BE")
    elif nama == "sekolah":
        box(c, -w, -h, 2 * w, 2 * h, "#8FD3EC")
        for x, r in ((-.3, .07), (-.22, .09), (.3, .08)):
            el(c, x * w, -h * .4, r * w * 1.4, r * w * .8, "#FFFFFF", .9)
        box(c, -w * .42, -h * .16, w * .84, h * .5, "#FFF3DB")
        poly(c, [(-w * .48, -h * .16), (0, -h * .32), (w * .48, -h * .16)], "#C4515A")
        for i in (-1, 1):
            box(c, i * w * .3 - w * .07, -h * .06, w * .14, h * .13, "#6FA8D8", 3)
        line(c, [(w * .4, h * .3), (w * .4, -h * .44)], "#8A93A5", w * .012)
        box(c, w * .4 - w * .16, -h * .44, w * .16, h * .05, "#D9432F")
        box(c, w * .4 - w * .16, -h * .39, w * .16, h * .05, "#FFFFFF")
        box(c, -w, y, 2 * w, h, "#8CC56B")
    elif nama == "rumah":
        box(c, -w, -h, 2 * w, 2 * h, "#FCE3B4")
        for i in range(-6, 7):
            box(c, i * w * .1, -h, w * .04, 2 * h, "#F8D79C")
        box(c, -w, y, 2 * w, h, "#D9955C")
    elif nama != "polos":
        raise ValueError(f"unknown tempat {nama!r}; use {', '.join(TEMPAT)}")


def _hati(c, x, y, r, a):
    c.new_path()
    c.move_to(x, y + r)
    c.curve_to(x - r * 1.9, y - r * .1, x - r * .9, y - r * 1.2, x, y - r * .35)
    c.curve_to(x + r * .9, y - r * 1.2, x + r * 1.9, y - r * .1, x, y + r)
    col(c, "#D9432F", a)
    c.fill()


def gambar(c, t, o):
    w, h = o["lebar"], o["tinggi"]
    if o["bingkai"]:
        box(c, -w / 2 - 14, -h / 2 - 8, w + 40, h + 70, "#000000", 12, .16)
        box(c, -w / 2 - 20, -h / 2 - 20, w + 40, h + 70, "#FFFDF6", 12)
    c.save()
    rr(c, -w / 2, -h / 2, w, h, 6 if o["bingkai"] else 0)
    c.clip()
    box(c, -w / 2, -h / 2, w, h, o["warna"])
    _tempat(c, o["tempat"], w, h)
    o["_isi"](c)
    if o["pudar"]:  # one corner stays pale
        g = cr.LinearGradient(w * .5, h * .5, w * .02, h * .08)
        for u, a in ((0, 1), (.45, .9), (1, 0)):
            g.add_color_stop_rgba(u, *hx("#FFFDF6", a * o["pudar"]))
        c.set_source(g)
        c.rectangle(-w / 2, -h / 2, w, h)
        c.fill()
    c.restore()
    if o["hati"] > 0:
        _hati(c, 0, -h * .36 - 5 * sin(o["_t"] * 4), 30 * o["hati"], min(1, o["hati"]))
