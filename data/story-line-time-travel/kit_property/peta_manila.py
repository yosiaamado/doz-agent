from engine.gambar import *

OPSI = dict(jadi=0)


def _pulau(c, titik, r):
    for i, (x, y) in enumerate(titik):
        el(c, x, y + 6, r[i], r[i] * .62, "#5C9A63")
    for i, (x, y) in enumerate(titik):
        el(c, x, y, r[i], r[i] * .62, "#8CC56B")


def gambar(c, t, o):
    """Simple map: a dashed line grows from MANILA to JAKARTA. Origin: its middle; 940 x 560. Islands are only hinted at."""
    box(c, -462, -268, 940, 560, "#000000", 40, .2)
    box(c, -470, -280, 940, 560, "#FFF9EC", 40)
    c.save()
    rr(c, -458, -268, 916, 536, 32)
    c.clip()
    box(c, -470, -280, 940, 560, "#7CC1DE")
    for i in range(14):
        x, y = -420 + (i * 197) % 860, -240 + (i * 83) % 500
        line(c, [(x, y), (x + 34, y)], "#A6D8EA", 6)
    _pulau(c, [(-420, -40), (-360, 30), (-300, 100)], (70, 80, 62))  # Sumatra
    _pulau(c, [(-250, 190), (-170, 204), (-90, 212), (-20, 216)], (56, 60, 58, 40))  # Java
    _pulau(c, [(-60, 20), (10, -20), (0, 60)], (100, 90, 86))  # Borneo
    _pulau(c, [(190, 40), (240, 90), (180, 110)], (46, 40, 34))  # Sulawesi
    _pulau(c, [(250, -204), (262, -150), (330, -92), (370, -40)], (58, 52, 42, 56))  # Philippines
    A, B = (262, -166), (-226, 186)
    n, u = 13, o["jadi"]
    for i in range(n):
        a = (i + .5) / n
        if a > u:
            break
        x, y = lerp(A[0], B[0], a), lerp(A[1], B[1], a) - 90 * sin(pi * a)
        el(c, x, y, 9, 9, "#FFFFFF")
    for (x, y), nama, dx, dy, tampil in ((A, "MANILA", -190, -18, 1), (B, "JAKARTA", 40, 56, u > .95)):
        el(c, x, y, 20, 20, "#FFFFFF")
        el(c, x, y, 13, 13, "#D9432F")
        if tampil:
            w = lebar_teks(c, nama, 48)
            box(c, x + dx - w / 2 - 18 + (0 if dx < 0 else w / 2), y + dy - 40, w + 36, 58, "#24304F", 14)
            text(c, nama, x + dx + (0 if dx < 0 else w / 2), y + dy + 6, 48, "#FFD84D")
    c.restore()
