from engine.gambar import *

OPSI = dict(kulit="#D99A68", bayang="#BC7D4E", arah="kanan")


def gambar(c, t, o):
    """An open hand, fingers spread, palm to us: ready for a high-five. Origin: the round hand of the character; 120 high."""
    c.scale(-1 if o["arah"] == "kiri" else 1, 1)
    k, b = o["kulit"], o["bayang"]
    for x0, x1, y1 in ((-22, -34, -84), (-7, -11, -98), (8, 13, -96), (22, 36, -78)):
        line(c, [(x0, -26), (x1, y1)], k, 17)
    line(c, [(-20, 2), (-52, -28)], k, 19)  # thumb, towards his head
    box(c, -31, -40, 62, 62, k, 25)
    c.new_path()
    c.arc(-22, 6, 26, -1.25, .2)
    garis(c, b, 4)
    line(c, [(-14, -28), (18, -24)], b, 3)
