from engine.gambar import *

OPSI = dict(ke=[960, 540], lama=1.8, putaran=2.5, kecil=.04)


def gerak(p, t, u, o):
    v = cl(t / o["lama"]) ** 2
    x, y = p["posisi"]
    r, a = math.hypot(x - o["ke"][0], y - o["ke"][1]) * (1 - v), math.atan2(y - o["ke"][1], x - o["ke"][0]) + v * 3
    p["posisi"] = [lerp(x, o["ke"][0] + r * cos(a), u), lerp(y, o["ke"][1] + r * sin(a), u)]
    p["putar"] += v * o["putaran"] * 2 * pi * u
    p["skala"] *= lerp(1, o["kecil"], v * u)
    if p.get("ciri"):
        for i, q in enumerate((-1, 1)):
            p["tangan"][i] = [lerp(p["tangan"][i][0], q * 175, u), lerp(p["tangan"][i][1], -30 + 30 * sin(p["_t"] * 14 + i), u)]
