from engine.gambar import *

OPSI = dict(arah="kanan", tinggi=-10)


def gerak(p, t, u, o):
    k, q = p["ciri"]["w"] / 82, 1 if o["arah"] == "kanan" else -1
    i = 1 if q > 0 else 0
    x, y = p["tangan"][i]
    p["tangan"][i] = [lerp(x, q * 235 * k, u), lerp(y, o["tinggi"] + 7 * sin(p["_t"] * 4), u)]
    p["miring"] += .05 * q * u
