from engine.gambar import *

OPSI = dict(lebar=380, tinggi=600, jatuh=0, warna="#5B7FB8")


def gambar(c, t, o):
    """A mattress stood against the wall. `jatuh` 0 to 1: it topples towards us and lies open on the floor.
    Origin: the middle of its foot, where wall and floor meet."""
    w, H = o["lebar"], o["tinggi"]
    a = cl(o["jatuh"]) * pi / 2
    s = sin(a)
    y = -H * cos(a) + H * .4 * s
    k = 1 + .42 * s
    p = [(-w / 2, 0), (w / 2, 0), (w / 2 * k, y), (-w / 2 * k, y)]
    if y < 0:  # its underside, still facing the room
        poly(c, [(x + 12, q + 6) for x, q in p], "#000000", .14)
        poly(c, p, "#EFE6D2")
        for i in range(1, 4):
            u = i / 4
            for q in (-.28, 0, .28):
                el(c, q * w * lerp(1, k, u), y * u, 8, 8 * abs(cos(a)) + 1, "#CFC09C")
        line(c, [(-w / 2 + 12, -8), (-w / 2 * k + 12, y + 12), (w / 2 * k - 12, y + 12), (w / 2 - 12, -8)], "#D8CDB4", 5)
        box(c, -w / 2 * k, y - 46 * s, w * k, 46 * s + 14, o["warna"], 12)
        return
    el(c, 0, y + 62, w * .5 * k + 26, 18, "#000000", .18)
    poly(c, [(-w / 2, 0), (w / 2, 0), (w / 2 * k, y), (-w / 2 * k, y)], o["warna"])  # the side one sleeps on
    for i in range(1, 6):
        x = -w / 2 + i * w / 6
        line(c, [(x, 4), (x * k, y - 4)], "#FFFFFF", 7, .22)
    h = 58 * s
    box(c, -w / 2 * k, y - 6, w * k, h, "#F4EEDF", 20)
    box(c, -w / 2 * k, y - 6, w * k, h * .42, o["warna"], 12)
    if s > .97:
        u = min(1, (s - .97) / .03)
        box(c, -104, 16 - 16 * u, 208, 76 * u, "#000000", 34, .12)
        box(c, -104, 8 - 16 * u, 208, 76 * u, "#FFFFFF", 34)
        box(c, -86, 60 * u - 6, 172, 12, "#DCE6F2", 6)
