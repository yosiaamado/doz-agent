from engine.gambar import *

OPSI = dict(uap=0, asap=0)


def gambar(c, t, o):
    """Doorway to Ibu's kitchen: tiles, a stove, a pot of rice. Origin: the floor under its middle; 250 x 620."""
    T = o["_t"]
    box(c, -147, -642, 294, 642, "#7A4B34", 6)
    c.save()
    c.rectangle(-125, -620, 250, 620)
    c.clip()
    box(c, -125, -620, 250, 620, "#CFE0D4")
    for i in range(7):
        line(c, [(-125, -600 + i * 62), (125, -600 + i * 62)], "#B4CBBB", 4)
    for i in range(5):
        line(c, [(-100 + i * 50, -620), (-100 + i * 50, -240)], "#B4CBBB", 4)
    box(c, -125, -70, 250, 70, "#B4694C")
    box(c, -125, -262, 250, 200, "#8E5836")
    box(c, -125, -276, 250, 22, "#F2E4C8")
    box(c, -76, -300, 152, 26, "#4A4D5C", 5)
    g = o["asap"]
    box(c, -62, -390, 124, 92, "#2A262C" if g > .5 else "#B9BDC8", 14)
    box(c, -72, -400, 144, 18, "#1D1A20" if g > .5 else "#9CA2B0", 8)
    el(c, 0, -406, 13, 10, "#1D1A20" if g > .5 else "#6E7484")
    if g > 0:
        box(c, -125, -620, 250, 620, "#2A262C", 0, .42 * g)
    c.restore()
    kepul(c, T, 0, -410, o["uap"], "#FFFFFF", .55, 120)
    kepul(c, T, 0, -400, o["asap"], "#3B363E", .8, 300, 1.7)


def kepul(c, T, x, y, kuat, warna, a, naik, besar=1.):
    """Puffs that rise, grow and fade."""
    if kuat <= 0:
        return
    for i in range(9):
        u = (T * .33 + i / 9) % 1
        r = (13 + 40 * u) * besar * (.5 + .5 * kuat)
        el(c, x + (24 + 46 * u) * besar * sin(i * 2.4 + u * 3), y - naik * u, r, r * .88, warna, a * kuat * (1 - u) * min(1, u * 8))
