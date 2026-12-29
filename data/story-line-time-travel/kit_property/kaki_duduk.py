from engine.gambar import *

OPSI = dict(warna="#474D5E", gelap="#3B4050", sepatu="#23202C")


def gambar(c, t, o):
    """Legs of someone sitting on a chair, facing us: short thighs, straight shins, polished shoes. Origin: the hip; the floor is 226 lower."""
    el(c, 0, 226, 128, 13, "#000000", .16)
    box(c, -92, -12, 184, 50, o["gelap"], 24)
    for q in (-1, 1):
        line(c, [(q * 60, 60), (q * 58, 188)], o["gelap"], 54)
        line(c, [(q * 48, 14), (q * 60, 52)], o["warna"], 76)
        line(c, [(q * 34, 84), (q * 84, 84)], "#000000", 5, .12)
        c.new_path()
        c.move_to(q * 62 - 40, 226)
        c.curve_to(q * 62 - 42, 184, q * 62 + 42, 184, q * 62 + 40, 226)
        c.close_path()
        col(c, o["sepatu"])
        c.fill()
        el(c, q * 62 - 8, 208, 13, 5, "#FFFFFF", .75)
