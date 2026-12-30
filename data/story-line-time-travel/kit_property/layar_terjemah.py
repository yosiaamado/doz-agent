from engine.gambar import *

OPSI = dict(tekan=0, jadi=0)


def gambar(c, t, o):
    """The translation machine on a laptop: one big button, a bar, BERES!. Origin: the middle of the screen; 348 x 218."""
    box(c, -174, -109, 348, 218, "#FFF9EC")
    box(c, -174, -109, 348, 42, "#7D5A9B")
    text(c, "MESIN PENERJEMAH", 0, -78, 25, "#FFF9EC")
    d = 6 * o["tekan"]
    box(c, -148, -42 + 8, 296, 78, "#B23A28", 22)
    box(c, -148, -42 + d, 296, 78, "#D9432F", 22)
    text(c, "TERJEMAHKAN", 0, -9 + d, 31, "#FFF9EC")
    text(c, "SEMUA", 0, 23 + d, 31, "#FFD84D")
    box(c, -148, 60, 296, 30, "#E3D6BD", 15)
    u = o["jadi"]
    if u > 0:
        box(c, -148, 60, max(30, 296 * u), 30, "#57A96C", 15)
    if u >= 1:
        text(c, "BERES!", 0, 84, 26, "#FFF9EC")
