from engine.gambar import *

OPSI = dict(waktu="malam")
_W = {"malam": ("#3A4664", "#2C3753", "#222C46"), "siang": ("#D9B98C", "#C7A575", "#B08D5E")}


def lapis(o):
    a, b, d = _W[o["waktu"]]

    def lantai(c):
        penuh(c, a)
        for i in range(-6, 26):
            line(c, [(i * 118, -700), (i * 118, 1900)], d, 4, .8)
            for j in range(5):
                y = -640 + j * 520 + (i * 211) % 420
                line(c, [(i * 118, y), (i * 118 + 118, y)], d, 4, .8)
            if i % 3 == 0:
                box(c, i * 118 + 3, -700, 112, 2600, b, 0, .5)
        if o["waktu"] == "malam":  # the window's light lies on the floor
            for x in (0, 210):
                poly(c, [(980 + x, -140), (1170 + x, -100), (1010 + x, 420), (820 + x, 380)], "#8FA6D8", .3)

    return [dict(gambar=lantai)]
