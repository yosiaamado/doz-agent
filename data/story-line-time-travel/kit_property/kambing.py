from engine.gambar import *

OPSI = dict(kacamata=1, miring_kacamata=0, kunyah=1, bulu="#EFE6D6", gelap="#D5C7AE", hadap="kiri")
_TANDUK, _KUPING, _MONCONG = "#8A6F55", "#D9A08C", "#F8F1E4"


def kacamata(c, a=1):
    """Black sunglasses, in head units."""
    for q in (-1, 1):
        box(c, q * 34 - 29, -26, 58, 42, "#17141C", 15, a)
        line(c, [(q * 34 - 13, -14), (q * 34 - 2, -14)], "#FFFFFF", 6, .75 * a)
    line(c, [(-8, -14), (8, -14)], "#17141C", 9, a)
    for q in (-1, 1):
        line(c, [(q * 60, -14), (q * 74, -20)], "#17141C", 8, a)


def muka(c, t=0, pakai=1, miring=0, kunyah=0, bulu="#EFE6D6", gelap="#D5C7AE"):
    """The goat's head from the front: about 200 wide, 230 high, origin between the eyes."""
    for q in (-1, 1):  # horns, ears
        c.new_path()
        c.move_to(q * 20, -56)
        c.curve_to(q * 28, -108, q * 58, -124, q * 74, -104)
        garis(c, _TANDUK, 17)
        c.save()
        c.translate(q * 62, -30)
        c.rotate(q * .42)
        el(c, q * 30, 0, 38, 17, gelap)
        el(c, q * 32, 2, 25, 9, _KUPING)
        c.restore()
    k = 5 * kunyah * sin(t * 7)
    poly(c, [(-14, 84), (14, 84), (k, 124)], gelap)  # beard
    c.new_path()  # long face
    c.move_to(-60, -34)
    c.curve_to(-60, -84, 60, -84, 60, -34)
    c.curve_to(60, 10, 44, 40, 42, 64)
    c.curve_to(38, 100, -38, 100, -42, 64)
    c.curve_to(-44, 40, -60, 10, -60, -34)
    col(c, bulu)
    c.fill()
    el(c, 0, -66, 30, 17, gelap)
    el(c, k * .5, 62, 42, 33, _MONCONG)
    for q in (-1, 1):
        el(c, q * 13 + k * .3, 50, 5, 7, "#7A5A4E")
    line(c, [(k - 17, 78), (k - 4, 75), (k + 16, 77)], "#7A5A4E", 5)  # not impressed
    if pakai < 1 or miring:
        for q in (-1, 1):
            el(c, q * 34, -8, 13, 14, "#F0C04A")
            box(c, q * 34 - 9, -11, 18, 6, TINTA, 3)
    if pakai:
        c.save()
        c.translate(0, 16 * miring)
        c.rotate(.34 * miring)
        kacamata(c, pakai)
        c.restore()


def gambar(c, t, o):
    """Goat, body from the side, head to us. Origin: the ground under its middle; 430 x 400."""
    if o["hadap"] == "kanan":
        c.scale(-1, 1)
    a, b, T = o["bulu"], o["gelap"], o["_t"]
    el(c, 0, 0, 190, 18, "#000000", .15)
    for x, h in ((-74, b), (118, b)):  # far legs
        line(c, [(x, -130), (x + 4, -16)], h, 27)
        box(c, x - 12, -22, 32, 22, "#5B4A40", 6)
    c.new_path()  # tail
    c.move_to(150, -218)
    c.curve_to(182, -240, 194, -262, 186, -286 + 7 * sin(T * 6))
    garis(c, b, 22)
    el(c, 32, -186, 138, 82, a)
    el(c, 40, -128, 108, 30, b, .8)
    el(c, 66, -206, 44, 30, "#A98A6C")
    for x in (-104, 90):
        line(c, [(x, -140), (x, -16)], a, 30)
        box(c, x - 17, -22, 34, 22, "#5B4A40", 6)
    line(c, [(-74, -200), (-112, -262)], a, 74)  # neck
    line(c, [(-128, -196), (-76, -176)], "#D9432F", 13)  # collar
    el(c, -106, -178, 12, 13, "#F0B429")
    c.save()
    c.translate(-124, -300 + 3 * sin(T * 2.1))
    c.rotate(.04 * sin(T * 1.3))
    muka(c, T, o["kacamata"], o["miring_kacamata"], o["kunyah"], a, b)
    c.restore()
