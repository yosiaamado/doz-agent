from engine.gambar import *

OPSI = dict(jadi=1, warna="#2E8453")


def gambar(c, t, o):
    u = o["jadi"]
    if u <= 0:
        return
    p, q = [(-90, 60), (-40, 20), (0, 40), (90, -60)], []
    for i in range(max(2, int(u * 30))):
        v = i / 30 * 3
        j = min(2, int(v))
        q.append((lerp(p[j][0], p[j + 1][0], v - j), lerp(p[j][1], p[j + 1][1], v - j)))
    line(c, q, o["warna"], 15)
    if u >= 1:
        poly(c, [(112, -86), (108, -28), (58, -68)], o["warna"])
