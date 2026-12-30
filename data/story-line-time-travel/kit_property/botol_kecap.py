from engine.gambar import *

OPSI = dict()


def gambar(c, t, o):
    """A bottle of sweet soy sauce without a brand: Mbah's phone stand. Origin: the middle of its underside; 250 high."""
    el(c, 0, 0, 52, 8, "#000000", .18)
    box(c, -42, -168, 84, 168, "#3A211B", 16)
    poly(c, [(-42, -150), (-16, -206), (16, -206), (42, -150)], "#3A211B")
    box(c, -18, -240, 36, 42, "#D9432F", 7)
    box(c, -42, -128, 84, 84, "#FFD84D")
    text(c, "KECAP", 0, -76, 25, "#7A2E1E")
    box(c, 26, -160, 9, 150, "#FFFFFF", 4, .18)
