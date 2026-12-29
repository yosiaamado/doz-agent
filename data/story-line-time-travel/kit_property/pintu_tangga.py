from engine.gambar import *

OPSI = dict(buka=0)


def gambar(c, t, o):
    """Door to the stairs. Origin: middle of the threshold; 230 x 600."""
    box(c, -131, -616, 262, 616, "#8E5836", 8)
    box(c, -115, -600, 230, 600, "#5E6B78")
    for i in range(7):  # steps behind it
        y = -i * 62
        box(c, -115, y - 62, 230, 62, "#B9C2CB")
        box(c, -115, y - 62, 230, 18, "#DCE2E8")
    box(c, -115, -600, 230, 166, "#93A0AD")
    u = 1 - .82 * o["buka"]  # hinged on the left
    c.save()
    c.translate(-115, 0)
    s = 26 * o["buka"]
    poly(c, [(0, -600), (230 * u, -600 - s), (230 * u, s), (0, 0)], "#2F8078")
    poly(c, [(26 * u, -430), (204 * u, -430 - s * .7), (204 * u, -70 + s * .7), (26 * u, -70)], "#276B64")
    el(c, 206 * u, -290, 13 * max(u, .4), 13, "#F0B429")
    c.restore()
    box(c, -104, -766, 208, 76, "#2F8078", 12)
    text(c, "TANGGA", 0, -712, 46, "#FFF9EC")
    o["_catat"]("tangga", -96, -754, 96, -702)
