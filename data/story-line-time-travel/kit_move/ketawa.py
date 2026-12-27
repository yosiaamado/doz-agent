from engine.gambar import *

OPSI = {}


def gerak(p, t, u, o):
    T = p["ciri"]["T"]
    for i, (x, y) in enumerate(((-30, T * .715), (38, T * .667))):
        a, b = p["tangan"][i]
        p["tangan"][i] = [lerp(a, x, u), lerp(b, y, u)]
    p["posisi"][1] -= 10 * abs(sin(p["_t"] * 11)) * u
    p["miring"] = lerp(p["miring"], -.16 + .05 * sin(p["_t"] * 11), u)
