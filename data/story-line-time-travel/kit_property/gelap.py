from engine.gambar import *

OPSI = dict(kuat=.75, warna="#0A0C1E", lampu=[[960, 400, 700, 1]])


def gambar(c, t, o):
    if o["kuat"] <= 0:
        return
    c.push_group()
    col(c, o["warna"], o["kuat"])
    c.paint()
    c.set_operator(cr.OPERATOR_DEST_OUT)
    for x, y, r, a in o["lampu"]:
        g = cr.RadialGradient(x, y, 0, x, y, r)
        for u, k in ((0, 1), (.35, .92), (.7, .4), (1, 0)):
            g.add_color_stop_rgba(u, 0, 0, 0, a * k)
        c.set_source(g)
        c.rectangle(x - r, y - r, 2 * r, 2 * r)
        c.fill()
    c.pop_group_to_source()
    c.paint()
