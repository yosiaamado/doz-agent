from engine.gambar import *

OPSI = dict(nama="BURSA")


def gambar(c, t, o):
    """Front of a stock exchange that does not exist. Origin: the ground in the middle of its door; 1000 wide, 790 high."""
    box(c, -520, -640, 1040, 640, "#D9D2C2")
    box(c, 440, -640, 80, 640, "#000000", 0, .08)
    poly(c, [(-560, -640), (560, -640), (0, -790)], "#E9E2D3")
    poly(c, [(-430, -652), (430, -652), (0, -766)], "#CFC6B2")
    box(c, -560, -650, 1120, 32, "#F3EEE2", 6)
    box(c, -330, -606, 660, 118, "#24304F", 14)
    text(c, str(o["nama"]), 0, -512, 100, "#FFD84D")
    for x in (-440, -262, 262, 440):
        box(c, x - 34, -470, 68, 452, "#F3EEE2")
        box(c, x + 8, -470, 26, 452, "#000000", 0, .07)
        box(c, x - 46, -482, 92, 24, "#FFFDF6", 5)
        box(c, x - 46, -26, 92, 26, "#FFFDF6", 5)
    box(c, -200, -440, 400, 440, "#5E7C8F", 8)
    for q in (-1, 1):
        box(c, q * 96 - 88, -424, 176, 424, "#9FC8D8", 4)
        poly(c, [(q * 96 - 60, -424), (q * 96 - 20, -424), (q * 96 - 70, 0), (q * 96 - 88, 0), (q * 96 - 88, -190)], "#FFFFFF", .3)
        box(c, q * 26 - 6, -240, 12, 90, "#F0B429", 5)
