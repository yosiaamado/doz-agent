from engine.gambar import *

OPSI = dict(kosong=True, jumlah=1, benih=1)


def _satu(c, kosong, i):
    a, b, pita = "#F1EEE4", "#D3CDBC", "#3E8E57"
    if kosong:  # emptied: flat on the ground, its mouth open
        el(c, 0, 2, 104, 13, "#000000", .16)
        c.new_path()
        c.move_to(-96, 0)
        c.curve_to(-110, -34, -70, -44, -30, -38)
        c.curve_to(10, -52, 60, -44, 92, -34)
        c.line_to(108, -4)
        c.curve_to(60, 8, -50, 8, -96, 0)
        c.close_path()
        col(c, a)
        c.fill()
        poly(c, [(-6, -44), (16, -45), (26, 3), (2, 4)], pita)
        for x in (-62, -34, 48):
            line(c, [(x, -34), (x + 14, -6)], b, 6)
        el(c, 100, -19, 11, 16, "#8A7F69")
        for k in range(5):
            el(c, 122 + k * 9, 0 - (k * 5) % 8, 4, 4, "#FFFFFF")
        return
    el(c, 0, -2, 84, 13, "#000000", .18)
    rr(c, -74, -196, 148, 196, 26)
    col(c, a)
    c.fill()
    box(c, 34, -190, 40, 186, b, 20, .7)
    box(c, -74, -128, 148, 46, pita)
    line(c, [(-62, -184), (62, -184)], "#B98B5E", 7)
    for x in (-66, 66):
        poly(c, [(x - 12, -190), (x + 12, -190), (x + (9 if x > 0 else -9), -212)], a)


def gambar(c, t, o):
    """Plain fertiliser sacks, no name on them. Origin: the ground. `jumlah` empty ones lie scattered, or full ones stand in a row."""
    r = random.Random(o["benih"])
    n = int(o["jumlah"])
    if o["kosong"]:
        for i in range(n):
            c.save()
            c.translate((i - (n - 1) / 2) * 172 + r.uniform(-26, 26) * (n > 1), (i % 3) * 34 - 20 * (n > 1))
            if i % 2:
                c.scale(-1, 1)
            c.rotate(r.uniform(-.1, .1) * (n > 1))
            _satu(c, True, i)
            c.restore()
    else:
        for i in range(n):
            u = cl(o["jumlah"] - i) if o["jumlah"] < i + 1 else 1
            c.save()
            c.translate((i % 5 - (min(n, 5) - 1) / 2) * 158, -(i // 5) * 178)
            _satu(c, False, i)
            c.restore()
