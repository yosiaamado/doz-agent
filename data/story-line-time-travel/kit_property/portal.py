from engine.gambar import *

OPSI = dict(buka=1, jari=300, warna="#6FE3FF", warna2="#8A5BFF")


def gambar(c, t, o):
    r = o["jari"] * o["buka"]
    if r <= 1:
        return
    s = o["_t"]
    glow(c, 0, 0, r * 1.9, o["warna"], .55)
    c.save()
    c.scale(.82, 1)
    for i, (k, w) in enumerate(((1, o["warna"]), (.9, o["warna2"]), (.74, "#3B2A78"), (.54, "#1B1540"))):
        c.new_path()
        for j in range(72):
            a = j * pi / 36
            q = r * k * (1 + .035 * sin(a * 7 + s * (4 - i)) + .02 * sin(a * 3 - s * 5))
            c.line_to(q * cos(a), q * sin(a))
        c.close_path()
        col(c, w)
        c.fill()
    for i in range(5):  # spiral arms running inwards
        titik = []
        for j in range(20):
            v = j / 19
            a = i * 2 * pi / 5 + v * 3.4 + s * 3
            titik.append((r * .86 * (1 - v) * cos(a), r * .86 * (1 - v) * sin(a)))
        line(c, titik, o["warna"], r * .022, .75)
    el(c, 0, 0, r * .12, r * .12, "#FFFFFF")
    for i in range(16):
        v = (s * .5 + i * .37) % 1
        a = i * 2.4 + v * 2
        el(c, r * 1.35 * (1 - v) * cos(a), r * 1.35 * (1 - v) * sin(a), 7 * (1 - v) + 2, 7 * (1 - v) + 2, "#FFFFFF", .9)
    c.restore()
