from engine.gambar import *

OPSI = dict(jumlah=3, nyala=True)


def _kamera(c, i, t, nyala):
    for q in (-46, 0, 46):
        line(c, [(0, -330), (q * 1.8, 0)], "#23262F", 15)
    box(c, -92, -486, 184, 132, "#2B2F3B", 18)
    box(c, -78, -472, 156, 104, "#3A3F4E", 12)
    box(c, -60, -458, 88, 62, "#9FC4D0", 6)
    el(c, 54, -444, 12, 12, "#FF4A3A" if nyala and (t * 1.6 + i * .3) % 1 < .7 else "#7A2B24")
    box(c, -50, -522, 120, 26, "#23262F", 10)
    line(c, [(-92, -400), (-150, -370)], "#23262F", 14)


def gambar(c, t, o):
    """Television cameras on tripods, seen from behind: everybody is filming him. Origin: the ground, middle of the row."""
    n = int(o["jumlah"])
    for i in range(n):
        c.save()
        c.translate((i - (n - 1) / 2) * 330, (i % 2) * -26)
        _kamera(c, i, o["_t"], o["nyala"])
        c.restore()
