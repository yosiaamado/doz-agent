from engine.gambar import *

OPSI = dict(kulit="#D99A68", bayang="#BC7D4E", arah="kanan")


def gambar(c, t, o):
    """The hand that holds a book or a sheet by its lower edge: fist below, thumb in front. Origin: the round hand of the character."""
    c.scale(-1 if o["arah"] == "kiri" else 1, 1)
    el(c, 0, 0, 27, 25, o["kulit"])
    line(c, [(-6, 2), (8, -34)], o["bayang"], 25)
    line(c, [(-8, 1), (6, -35)], o["kulit"], 21)
