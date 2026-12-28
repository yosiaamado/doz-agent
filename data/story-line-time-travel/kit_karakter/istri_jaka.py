from engine.gambar import *

KULIT, BAYANG = "#C08457", "#9E673F"
RAMBUT, TERANG = "#2A1B1E", "#4A3034"
JEPIT, JEPIT2 = "#2FB5AC", "#1F8C85"


def gulungan(c):
    """Hair twisted up at the back, held by a big claw clip; loose ends stick out above it."""
    for x0, x1, y1 in ((-30, -58, -150), (30, 60, -148)):
        poly(c, [(x0 - 16, -120), (x1, y1), (x0 + 16, -132)], RAMBUT)
    for x, y, a, b in ((-24, -134, 42, 36), (26, -132, 40, 34), (0, -146, 40, 36)):
        el(c, x, y, a, b, RAMBUT)
    c.new_path()
    c.arc(0, -138, 26, pi * 1.1, pi * 1.9)
    garis(c, TERANG, 5)


def _jepit(c):
    """The claw clip, on top of the head: seen from every distance."""
    box(c, -46, -146, 92, 30, JEPIT, 14)
    for i in range(4):
        poly(c, [(-42 + i * 23, -122), (-24 + i * 23, -122), (-33 + i * 23, -92)], JEPIT)
    box(c, -46, -128, 92, 8, JEPIT2, 4)
    el(c, 0, -146, 13, 10, JEPIT2)


def rambut(c, belakang):
    if belakang:
        el(c, 0, -4, 98, 96, RAMBUT)
        _jepit(c)
        return
    c.new_path()  # pulled back from a middle parting
    c.move_to(-97, 26)
    c.curve_to(-114, -82, -58, -114, 0, -112)
    c.curve_to(58, -114, 114, -82, 97, 26)
    c.curve_to(92, -18, 60, -58, 0, -72)
    c.curve_to(-60, -58, -92, -18, -97, 26)
    col(c, RAMBUT)
    c.fill()
    for q in (-1, 1):
        c.new_path()
        c.move_to(q * 8, -80)
        c.curve_to(q * 44, -78, q * 74, -54, q * 88, -20)
        garis(c, TERANG, 5)
        c.new_path()  # a loose strand in front of the ear
        c.move_to(q * 90, -6)
        c.curve_to(q * 104, 24, q * 92, 46, q * 100, 66)
        garis(c, RAMBUT, 8)
        el(c, q * 90, 32, 6, 6, "#F0B429")
        line(c, [(q * 25, 33), (q * 44, 35)], BAYANG, 4, .7)
    _jepit(c)


def daster(c, belakang):
    """House dress: magenta with large white leaves, a cream yoke, to below the knee."""
    n = 0
    for j in range(6):
        for i in range(5):
            x, y = -124 + i * 66 + (j % 2) * 33, 92 + j * 44
            c.save()
            c.translate(x, y)
            c.rotate((n * 1.3) % 3.1)
            for q in (-1, 1):
                el(c, q * 13, 0, 13, 7.5, "#FFE3EE", .95)
            el(c, 0, 0, 5, 5, "#F6C945")
            c.restore()
            n += 1
    if belakang:
        return
    poly(c, [(-34, 0), (34, 0), (0, 40)], KULIT)
    c.new_path()
    c.move_to(-50, 0)
    c.curve_to(-40, 58, 40, 58, 50, 0)
    garis(c, "#FFF3DB", 12)
    for y in (68, 96):
        el(c, 0, y, 6, 6, "#FFF3DB")


VARIAN = {
    "biasa": dict(kulit=KULIT, bayang=BAYANG, baju="#CF3F7E", baju2="#A92E63", celana="#A92E63", w=88, T=262, kaki=134,
                  gaun=True, bulu_mata=True, rambut=rambut, sanggul=gulungan, motif=daster),
}
SUARA = {"piper": dict(nada=3, tempo=1.02), "gemini": dict(voice="Autonoe")}
