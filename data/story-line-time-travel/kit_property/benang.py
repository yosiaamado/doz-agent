from engine.gambar import *

OPSI = dict(warna="#7B57A8", gelap="#5F4189", putaran=0)


def gambar(c, t, o):
    """A spool of thread standing up, its loose end running off to the right. Origin: its centre."""
    line(c, [(58, 60), (110, 104), (170, 88), (230, 112), (300, 100)], o["warna"], 7)
    el(c, 0, 92, 96, 22, "#000000", .16)
    box(c, -84, 62, 168, 30, "#D9B98C", 13)
    box(c, -84, 78, 168, 14, "#B08D5E", 7)
    box(c, -66, -72, 132, 140, o["warna"], 12)
    for i in range(9):
        y = -62 + ((i * 15 + o["putaran"] * 60) % 132)
        line(c, [(-62, y + 5), (62, y - 5)], o["gelap"], 4, .7)
    box(c, 36, -70, 30, 136, o["gelap"], 8, .4)
    box(c, -84, -92, 168, 28, "#E8CDA4", 13)
    el(c, 0, -80, 22, 7, "#8E5836")
