from engine.gambar import *

OPSI = dict(alat="tv")


def gambar(c, t, o):
    """The broadcast from the exchange on a television or a laptop: stage, bell, the people in `isi`. Origin: the screen's centre, 420 x 270."""
    if o["alat"] == "laptop":
        poly(c, [(-222, 152), (222, 152), (262, 196), (-262, 196)], "#B9BDC8")
        box(c, -262, 190, 524, 14, "#8A93A5", 6)
        box(c, -226, -151, 452, 304, "#3A3F4E", 16)
    else:
        box(c, -240, -165, 480, 330, "#23262F", 18)
        for q in (-1, 1):
            line(c, [(q * 110, 160), (q * 134, 196)], "#23262F", 16)
    c.save()
    rr(c, -210, -135, 420, 270, 8)
    c.clip()
    box(c, -210, -135, 420, 270, "#1B1C38")
    glow(c, 0, -40, 280, "#8A5BFF", .4)
    box(c, -210, 84, 420, 60, "#3A3E63")
    r = random.Random(5)
    for i in range(26):
        x, y = -210 + r.random() * 420, (r.random() * 270 + o["_t"] * 60 * (1 + r.random())) % 270 - 135
        box(c, x, y, 9, 6, ("#E8743B", "#3FA66B", "#F0B429", "#3F7FBF", "#D9432F")[i % 5], 2)
    o["_isi"](c)
    box(c, -198, -123, 92, 32, "#D9432F", 8)
    text(c, "LIVE", -152, -98, 27, "#FFF9EC")
    c.restore()
    poly(c, [(-150, -135), (-100, -135), (-180, 135), (-210, 135), (-210, 60)], "#FFFFFF", .05)
