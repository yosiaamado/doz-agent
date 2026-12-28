from engine.gambar import *

OPSI = dict(warna="#C99B63", gelap="#A97C48", ujung=70)


def gambar(c, t, o):
    """A roll of brown tape lying towards us, its end hanging loose. Origin: its centre."""
    if o["ujung"]:
        line(c, [(48, 14), (52, 14 + o["ujung"])], o["warna"], 20)
    el(c, 0, 5, 62, 62, "#000000", .16)
    el(c, 0, 0, 62, 62, o["warna"])
    for r in (54, 46):
        c.new_path()
        c.arc(0, 0, r, 0, 2 * pi)
        garis(c, o["gelap"], 3, .7)
    el(c, 0, 0, 38, 38, "#EADBC0")
    el(c, 0, 0, 30, 30, "#4A3A33")
