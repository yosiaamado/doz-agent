from engine.gambar import *

OPSI = {}


def gerak(p, t, u, o):
    k = p["ciri"]["w"] / 82
    for i, (x, y) in enumerate(((-6 * k, 128), (52 * k, 112 + 5 * abs(sin(p["_t"] * 6))))):
        a, b = p["tangan"][i]
        p["tangan"][i] = [lerp(a, x, u), lerp(b, y, u)]
    p["miring"] += .05 * u
    p["lirik"] = [lerp(p["lirik"][0], .2, u), lerp(p["lirik"][1], .9, u)]
