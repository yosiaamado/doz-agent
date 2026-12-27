from engine.gambar import *

OPSI = dict(api=True)


def gambar(c, t, o):
    if o["api"]:
        for i in range(7):
            q, h = -75 + i * 24, 22 + 10 * sin(t * 17 + i * 2)
            poly(c, [(q - 9, 95), (q, 95 - h), (q + 9, 95)], "#4FA8F0", .9)
    c.new_path()
    c.arc(0, 0, 140, .12, pi - .12)
    c.close_path()
    col(c, "#33333D")
    c.fill()
    line(c, [(135, 15), (255, -15)], "#6B4A3A", 24)
    el(c, 0, 15, 128, 20, "#C9803A")
    r = random.Random(2)
    for i in range(34):
        q = abs(sin(t * 6 + i * .9)) * 24 * (i % 4 == 0)
        el(c, -103 + r.random() * 206, 12 - r.random() * 18 - q, 8, 6,
           ("#E8A04C", "#D98A35", "#F6D27A", "#3E8E57", "#D9432F")[i % 5])
    for i in range(4):
        u = (t * .35 + i / 4) % 1
        p = [(-65 + i * 45 + 16 * sin(j * .8 + t * 2 + i), -30 - u * 230 - j * 16) for j in range(7)]
        line(c, p, "#FFFFFF", 20, .35 * sin(pi * u))
