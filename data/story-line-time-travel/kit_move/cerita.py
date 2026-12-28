from engine.gambar import *

OPSI = dict(mulut=True, tangan=True)


def gerak(p, t, u, o):
    k, j = p["ciri"]["w"] / 62, sin(p["_t"] * 9) * .5 + .5
    for i, (x, y) in enumerate(() if not o["tangan"] else ((-70 * k, (30 + 25 * j) * k), (150 * k, (-20 - 26 * j) * k))):
        a, b = p["tangan"][i]
        p["tangan"][i] = [lerp(a, x, u), lerp(b, y, u)]
    p["miring"] += .06 * sin(p["_t"] * 4) * u
    if o["mulut"]:
        p["bicara"] = max(p["bicara"], u * (.25 + .75 * abs(sin(p["_t"] * 13) * cos(p["_t"] * 5.1))))
