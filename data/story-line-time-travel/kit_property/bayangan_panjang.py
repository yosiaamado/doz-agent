from engine.gambar import *

OPSI = dict(panjang=520, lebar=150, kuat=.5, warna="#1B1030", geser=0)


def gambar(c, t, o):
    """The shadow of somebody who stands in a bright door, falling towards us. Origin: his feet."""
    L, w, g = o["panjang"], o["lebar"], o["geser"]
    c.new_path()
    for q in (-1, 1):  # two legs
        c.move_to(q * w * .18 - w * .1, 0)
        c.line_to(q * w * .18 + w * .1, 0)
        c.line_to(q * w * .24 + w * .16 + g * .42, L * .42)
        c.line_to(q * w * .24 - w * .16 + g * .42, L * .42)
        c.close_path()
    col(c, o["warna"], o["kuat"])
    c.fill()
    c.new_path()  # body, shoulders, head in one piece
    c.move_to(-w * .4 + g * .42, L * .42)
    c.line_to(w * .4 + g * .42, L * .42)
    c.curve_to(w * .62 + g * .6, L * .6, w * .76 + g * .7, L * .7, w * .62 + g * .78, L * .78)
    c.curve_to(w * .4 + g * .8, L * .82, w * .26 + g * .8, L * .81, w * .24 + g * .8, L * .82)
    c.curve_to(w * .62 + g * .9, L * .84, w * .6 + g, L * 1.02, g, L * 1.02)
    c.curve_to(-w * .6 + g, L * 1.02, -w * .62 + g * .9, L * .84, -w * .24 + g * .8, L * .82)
    c.curve_to(-w * .26 + g * .8, L * .81, -w * .4 + g * .8, L * .82, -w * .62 + g * .78, L * .78)
    c.curve_to(-w * .76 + g * .7, L * .7, -w * .62 + g * .6, L * .6, -w * .4 + g * .42, L * .42)
    c.close_path()
    col(c, o["warna"], o["kuat"])
    c.fill()
