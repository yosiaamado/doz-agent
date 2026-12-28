from engine.gambar import *

OPSI = dict(arah="kanan", tinggi=118, jauh=205)


def gerak(p, t, u, o):
    k, q = p["ciri"]["w"] / 82, 1 if o["arah"] == "kanan" else -1
    i = 1 if q > 0 else 0
    x, y = p["tangan"][i]
    p["tangan"][i] = [lerp(x, q * o["jauh"] * k, u), lerp(y, o["tinggi"] + 3 * sin(p["_t"] * 3), u)]
    p["miring"] += .04 * q * u
