from engine.gambar import *

OPSI = dict(bagus=0)


def gambar(c, t, o):
    """Hand-made note on the lift door: LIFT RUSAK, later corrected to LIFT BAGUS. Origin: its middle; 230 x 200."""
    b = o["bagus"]
    box(c, -111, -94, 230, 200, "#000000", 5, .16)
    box(c, -115, -100, 230, 200, "#FFF9EC", 5)
    for q in (-1, 1):
        c.save()
        c.translate(q * 92, -94)
        c.rotate(q * .7)
        box(c, -32, -11, 64, 22, "#F0D9A0", 3, .9)
        c.restore()
    text(c, "LIFT", 0, -26, 66, "#2B3450")
    text(c, "RUSAK", 0, 32 if b else 48, 46 if b else 62, "#D9432F", a=.55 if b else 1)
    if b:
        line(c, [(-88, 24), (88, 10)], "#2B3450", 9)
        text(c, "BAGUS", 0, 86, 54, "#2E8B57")
    o["_catat"]("kertas lift", -104, -74, 104, 90)
