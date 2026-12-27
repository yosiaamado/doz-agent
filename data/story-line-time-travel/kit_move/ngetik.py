from engine.gambar import *

OPSI = dict(laju=1, tinggi=.86)


def gerak(p, t, u, o):
    k, T = p["ciri"]["w"] / 82, p["ciri"]["T"]
    for i, q in enumerate((-1, 1)):
        x, y = p["tangan"][i]
        naik = 9 * abs(sin(p["_t"] * 13 * o["laju"] + i * 1.7))
        p["tangan"][i] = [lerp(x, q * 46 * k + 7 * sin(p["_t"] * 5 + i * 2), u), lerp(y, T * o["tinggi"] - naik, u)]
    p["lirik"] = [lerp(p["lirik"][0], .1 * sin(p["_t"] * 2.3), u), lerp(p["lirik"][1], .6, u)]
