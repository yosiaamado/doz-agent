from engine.gambar import *

OPSI = dict(waktu="siang", kiri=700, atas=610, napas=5)


def gambar(c, t, o):
    a, s = ("#4F9FC4", "#3B84A8") if o["waktu"] == "siang" else ("#4B4F86", "#3C406F")
    x0, top, b = o["kiri"], o["atas"], o["napas"] * sin(t * 1.9)
    c.new_path()
    c.move_to(x0, 800)
    c.curve_to(x0 - 18, top + 40, x0 + 20, top - b, x0 + 150, top - b)
    c.curve_to(x0 + 380, top - 6 - b, 1200, top + 38, 1330, top + 18)
    c.curve_to(1440, top, 1530, top + 60, 1535, 800)
    c.close_path()
    col(c, a)
    c.fill_preserve()
    c.save()
    c.clip()
    for i in range(14):
        box(c, x0 - 60 + i * 110, 500, 34, 400, s, 0, .8)
    c.restore()
    c.new_path()
    box(c, x0 - 6, 790, 1560 - x0, 36, s, 16)
