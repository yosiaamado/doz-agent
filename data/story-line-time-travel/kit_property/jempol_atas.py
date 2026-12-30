from engine.gambar import *

OPSI = dict(kulit="#9A6542", bayang="#7E4F31")


def gambar(c, t, o):
    """Thumbs up. Origin: the fist's centre, which covers the round hand; the thumb points up, the fingers lie to the right."""
    k, b = o["kulit"], o["bayang"]
    line(c, [(-12, -8), (-14, -66)], b, 30)
    line(c, [(-12, -8), (-15, -66)], k, 26)
    box(c, -36, -28, 70, 66, k, 24)
    for i in range(4):
        y = -18 + i * 16
        line(c, [(-2, y + 2), (32, y + 2)], b, 17)
        line(c, [(-2, y), (32, y)], k, 14)
