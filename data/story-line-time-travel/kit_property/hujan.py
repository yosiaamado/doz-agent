from engine.gambar import *

OPSI = dict(kuat=1, warna="#CFE4F2", miring=.16, tanah=1010, atap=None)


def gambar(c, t, o):
    """Falling streaks in world coordinates from x 0 to 1920; `atap` [x0, y, x1] keeps a strip dry down to `tanah`."""
    k, r = o["kuat"], random.Random(9)
    if k <= 0:
        return
    m, T = o["miring"], o["_t"]
    c.save()
    if o["atap"]:
        x0, y, x1 = o["atap"]
        c.rectangle(-700, -700, 3400, 700 + y)
        c.rectangle(-700, y, 700 + x0, 2400)
        c.rectangle(x1, y, 3400, 2400)
        c.rectangle(x0, o["tanah"], x1 - x0, 1600)
        c.clip()
    for i in range(int(330 * k)):
        x, dekat, a = r.uniform(-100, 2200), r.random(), r.random()
        L = 44 + 58 * dekat
        y = -520 + (a * 2300 + T * (1750 + 900 * dekat)) % 2300
        X = x - m * y
        line(c, [(X, y), (X - m * L, y + L)], o["warna"], 2.5 + 2.5 * dekat, .42 + .34 * dekat)
    for i in range(int(46 * k)):  # splashes on the ground
        x, y, u = r.uniform(0, 1920), o["tanah"] + r.uniform(0, 430), (T * 2.2 + r.random()) % 1
        c.save()
        c.translate(x, y)
        c.scale(1, .34)
        c.new_path()
        c.arc(0, 0, 8 + 30 * u, 0, 2 * pi)
        c.restore()
        garis(c, o["warna"], 3.5, .6 * (1 - u))
    c.restore()
