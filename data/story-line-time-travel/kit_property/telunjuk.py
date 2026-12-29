from engine.gambar import *

OPSI = dict(arah="kanan", kulit="#D99A68", bayang="#BC7D4E")


def gambar(c, t, o):
    """A fist with the index finger stretched out sideways: "you!". Origin: the fist's centre, which covers the round hand."""
    if o["arah"] == "kiri":
        c.scale(-1, 1)
    line(c, [(4, -12), (70, -16)], o["bayang"], 25)
    line(c, [(4, -14), (70, -18)], o["kulit"], 21)
    el(c, 0, 2, 29, 28, o["bayang"])
    el(c, -1, 0, 28, 27, o["kulit"])
    for i in range(3):
        line(c, [(10, 2 + i * 9), (24, 3 + i * 9)], o["bayang"], 4)
    line(c, [(-8, -10), (16, -4)], o["bayang"], 5)
