from engine.gambar import *

OPSI = dict(lebar=470, gelap="#17131F", kayu="#6F9A7C", tepi="#4F7459")


def gambar(c, t, o):
    """What we see when we peep through a door that is open a hand's width: dark on both sides. Origin: the middle of the gap, in screen pixels."""
    w = o["lebar"] / 2
    box(c, -1400, -1300, 1400 - w, 2600, o["gelap"])
    box(c, -w - 34, -1300, 34, 2600, "#33283A")
    box(c, w, -1300, 1400, 2600, o["gelap"])
    box(c, w, -1300, 46, 2600, o["tepi"])
    box(c, w + 46, -1300, 12, 2600, o["kayu"], 0, .5)
    for q in (-1, 1):
        grad(c, q * w, 0, q * (w - 60), 0, [(0, "#17131F"), (1, "#17131F")])
        c.rectangle(min(q * w, q * (w - 14)), -1300, 14, 2600)
        c.fill()
