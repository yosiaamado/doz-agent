from engine.gambar import *

OPSI = dict(jumlah=9, lebar=520)
_W = (("#2A1B1E", "#6FA8D8"), ("#7FB7A4", "#C79BB0"), ("#5A3525", "#F0B94F"), ("#2A1B1E", "#57A96C"), ("#C4515A", "#FFF3DB"), ("#33201C", "#D98C7A"), ("#8FC7D8", "#8E7AB8"))


def gambar(c, t, o):
    """People from behind, pushing to see something in front of them. Origin: the middle of the front row's shoulders."""
    n = int(o["jumlah"])
    for k in range(n):
        depan = k % 2
        x = -o["lebar"] / 2 + o["lebar"] * k / max(1, n - 1)
        y = (26 if depan else -34) + 7 * sin(o["_t"] * 5 + k * 1.9)
        r, b = _W[k % 7]
        box(c, x - 66, y + 30, 132, 190, b, 44)
        el(c, x, y - 18, 48, 48, r)
