from engine.gambar import *

OPSI = dict(tempo=1.7)


def gerak(p, t, u, o):
    k, T = p["ciri"]["w"] / 62, p["ciri"]["T"]
    suap = (t % o["tempo"]) / o["tempo"]
    naik = sin(pi * cl(suap * 1.6))
    p["tangan"] = [[lerp(p["tangan"][0][0], -86 * k, u), lerp(p["tangan"][0][1], T * .853, u)],
                   [lerp(p["tangan"][1][0], lerp(90, 28, naik) * k, u), lerp(p["tangan"][1][1], lerp(T * .8, -36, naik), u)]]
    kunyah = .5 if naik > .8 else .25 * abs(sin(p["_t"] * 14)) if suap > .6 else 0
    p["bicara"] = max(p["bicara"], kunyah * u)
    p["lirik"] = [p["lirik"][0], p["lirik"][1] * (1 - naik * u)]
    p["miring"] += .05 * sin(p["_t"] * 2) * u
