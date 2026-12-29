from engine.gambar import *

OPSI = dict(ikut=0, tekan=0, lonceng=0, goyang=0, tekan2=0, lebar=560)
MERAH, ABU, KUNING = "#E8443A", "#E9E2D3", "#FFD84D"


def _lonceng(c, o):
    n = o["lonceng"]
    k = 1 - .1 * o["tekan2"] + .1 * n
    c.scale(k, k)
    el(c, 0, 10, 92, 92, "#000000", .22)
    el(c, 0, 0, 92, 92, KUNING if n > .5 else ABU)
    c.save()
    c.translate(0, -44)
    c.rotate(.34 * o["goyang"] * sin(o["_t"] * 34))
    c.translate(0, 44)
    h = "#3B2747" if n > .5 else "#8D8494"
    el(c, 0, 42, 13, 12, h)
    col(c, h)
    c.new_path()
    c.move_to(-46, 32)
    c.curve_to(-28, 14, -36, -10, -32, -20)
    c.curve_to(-26, -52, 26, -52, 32, -20)
    c.curve_to(36, -10, 28, 14, 46, 32)
    c.close_path()
    c.fill()
    el(c, 0, -48, 8, 8, h)
    c.restore()
    if o["goyang"] > 0:
        for q in (-1, 1):
            for r in (112, 136):
                line(c, [(q * r * cos(a), -r * sin(a)) for a in (.15, .3, .45, .6, .75)], "#3B2747", 9, o["goyang"])


def gambar(c, t, o):
    """Follow button with the bell next to it. Origin: the middle of the two."""
    w, h, g = o["lebar"], 184, o["ikut"] > .5
    c.save()
    c.translate(-112, 0)
    k = 1 - .08 * o["tekan"]
    c.scale(k, k)
    box(c, -w / 2, -h / 2 + 12, w, h, "#000000", 92, .22)
    box(c, -w / 2, -h / 2, w, h, ABU if g else MERAH, 92)
    if g:
        line(c, [(-w / 2 + 62, 2), (-w / 2 + 84, 26), (-w / 2 + 122, -26)], "#3B2747", 16)
        text(c, "MENGIKUTI", 40, 23, 62, "#3B2747")
    else:
        text(c, "+ FOLLOW", 0, 30, 84, "#FFFFFF")
    c.restore()
    c.save()
    c.translate(w / 2 + 6, 0)
    _lonceng(c, o)
    c.restore()
    o["_catat"]("tombol follow", -w / 2 - 112, -h / 2, w / 2 + 98, h / 2)
