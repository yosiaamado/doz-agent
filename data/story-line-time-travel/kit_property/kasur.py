from engine.gambar import *

OPSI = dict(lebar=860, bantal="kanan", warna="#5B7FB8", angkat=0)


def gambar(c, t, o):
    """A mattress on the floor seen from the front. Origin: the middle of its front top edge; the floor is 74 lower."""
    w, g = o["lebar"], o["angkat"]
    el(c, 0, 80, w * .53, 20, "#000000", .16)
    if g > 0:  # the front edge held up: a dark gap where things disappear
        box(c, -w / 2 + 24, 30, w - 48, 46, "#1B1624", 8)
    c.translate(0, -34 * g)
    poly(c, [(-w / 2 + 40, -84), (w / 2 - 40, -84), (w / 2 - 6, 6), (-w / 2 + 6, 6)], o["warna"])
    for i in range(1, 7):  # stripes of the sheet, running away from us
        x = -w / 2 + i * w / 7
        line(c, [(x * .92, -82), (x, 2)], "#FFFFFF", 7, .22)
    box(c, -w / 2, -4, w, 78, "#F4EEDF", 24)
    box(c, -w / 2, -4, w, 34, o["warna"], 17)
    box(c, -w / 2, 12, w, 18, o["warna"])
    line(c, [(-w / 2 + 26, 56), (w / 2 - 26, 56)], "#D8CDB4", 4)
    q = {"kanan": 1, "kiri": -1}.get(o["bantal"], 0)
    if q:
        box(c, q * (w / 2 - 150) - 130, -132, 260, 104, "#000000", 40, .12)
        box(c, q * (w / 2 - 150) - 130, -140, 260, 104, "#FFFFFF", 44)
        box(c, q * (w / 2 - 150) - 112, -62, 224, 20, "#DCE6F2", 10)
