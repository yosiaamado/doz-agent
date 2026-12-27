from engine.gambar import *

OPSI = dict(waktu="siang")


def gambar(c, t, o):
    siang = o["waktu"] == "siang"
    box(c, 0, 0, 250, 95, "#FFFFFF" if siang else "#8D99C6", 44)
    box(c, 16, 57, 220, 30, "#EADFC8" if siang else "#7682B2", 15)
