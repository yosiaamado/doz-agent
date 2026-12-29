from engine.gambar import *

OPSI = dict(teks="RUANG\nRAPAT", lebar=420, tinggi=250, rebah=0, lepas=0)


def gambar(c, t, o):
    """A cardboard sign written with a marker. Origin: the tape at its upper left corner, on which it swings (`putar`)."""
    w, h = o["lebar"], o["tinggi"]
    c.translate(-22, -22)
    c.scale(1 + .1 * o["rebah"], 1 - .66 * o["rebah"])
    box(c, 8, 10, w, h, "#000000", 8, .18)
    box(c, 0, 0, w, h, "#FFF9EC", 8)
    box(c, 10, 10, w - 20, h - 20, "#2F6FB5", 6)
    box(c, 17, 17, w - 34, h - 34, "#FFF9EC", 4)
    s = str(o["teks"]).split("\n")
    n = len(s)
    for i, x in enumerate(s):
        uk = min(.8 * h / n, 100 * (w - 60) / lebar_teks(c, x, 100))
        c.save()
        c.translate(w / 2, h / 2 + (i - (n - 1) / 2) * h * .4 + uk * .36)
        c.rotate((-.015, .02)[i % 2])
        text(c, x, 0, 0, uk, "#24304F")
        c.restore()
    if o["rebah"] < .5:
        for x, y, r in ((6, 6, -.7), (w - 6, 6, .7)):
            if x > 50 and o["lepas"] >= 1:
                continue
            c.save()
            c.translate(x, y)
            c.rotate(r)
            box(c, -36, -12, 72, 24, "#C9A26B", 3, .92)
            c.restore()
