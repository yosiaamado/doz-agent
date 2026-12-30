from engine.gambar import *

OPSI = dict()


def gambar(c, t, o):
    """Poster backstage: GoTong's own talking AI, still three months away. Origin: its centre; 330 x 460."""
    box(c, -160, -224, 330, 460, "#000000", 6, .25)
    box(c, -165, -230, 330, 460, "#FFF9EC", 6)
    box(c, -153, -218, 306, 436, "#1E3A5F", 4)
    text(c, "GOTONG", 0, -150, 64, "#FFD84D")
    box(c, -100, -118, 200, 150, "#FFF9EC", 44)
    poly(c, [(-50, 20), (6, 26), (-60, 76)], "#FFF9EC")
    for q in (-1, 1):
        el(c, q * 40, -52, 12, 16, "#1E3A5F")
    c.new_path()
    c.arc(0, -40, 34, .4, pi - .4)
    garis(c, "#1E3A5F", 9)
    text(c, "AI NGOBROL", 0, 124, 48, "#FFF9EC")
    text(c, "SEPTEMBER 2022", 0, 180, 35, "#7FE09B")
