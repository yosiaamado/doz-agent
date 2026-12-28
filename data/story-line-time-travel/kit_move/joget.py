import math

OPSI = dict(laju=2.2)


def gerak(p, t, u, o):
    """Arms swing up and down in turn, hips and head go against them."""
    w, T = p["ciri"]["w"], p["ciri"]["T"]
    s = math.sin(t * o["laju"] * math.pi)
    santai = p["tangan"] or [[-w - 14, T * .86], [w + 14, T * .86]]
    tuju = [[-w * 1.7, T * (.12 - .34 * s)], [w * 1.7, T * (.12 + .34 * s)]]
    p["tangan"] = [[a + (b - a) * u for a, b in zip(x, y)] for x, y in zip(santai, tuju)]
    p["putar"] += .09 * s * u
    p["miring"] -= .16 * s * u
    p["posisi"] = [p["posisi"][0] + 14 * s * u, p["posisi"][1] - 16 * abs(math.cos(t * o["laju"] * math.pi)) * u]
