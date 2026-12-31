from engine.gambar import *

KULIT, BAYANG = "#A9714A", "#8A5735"
ANYAM, ANYAM2 = "#E3C27E", "#C09A55"


def caping(c, belakang):
    """The woven cone hat, the grey at his temples, a short grey moustache and the lines of someone who works in the sun."""
    if belakang:
        el(c, 0, -4, 97, 94, "#5B5557")
    else:
        el(c, 0, 0, 94, 90, KULIT)  # `dewasa` gives long trousers but also a beard shadow
        for q in (-1, 1):
            el(c, q * 90, -14, 13, 32, "#8D8488")
            line(c, [(q * 3, 32), (q * 27, 36)], "#8D8488", 10)
            line(c, [(q * 58, -4), (q * 72, -10)], BAYANG, 4, .9)
            line(c, [(q * 58, 8), (q * 72, 10)], BAYANG, 4, .9)
            line(c, [(q * 34, 48), (q * 44, 62)], BAYANG, 4, .7)
            line(c, [(q * 86, 10), (q * 42, 84)], "#7A5A3A", 5)
        line(c, [(-42, 84), (0, 94), (42, 84)], "#7A5A3A", 5)
        c.save()  # the shade of the brim on the forehead
        c.scale(94, 90)
        c.new_path()
        c.arc(0, 0, 1, pi * 1.04, pi * 1.96)
        c.close_path()
        c.restore()
        col(c, BAYANG, .45)
        c.fill()
    c.new_path()
    c.move_to(-172, -34)
    c.curve_to(-110, -74, -40, -142, 0, -172)
    c.curve_to(40, -142, 110, -74, 172, -34)
    c.curve_to(100, -10 if belakang else -52, -100, -10 if belakang else -52, -172, -34)
    c.close_path()
    col(c, ANYAM)
    c.fill_preserve()
    c.save()
    c.clip()
    for i in range(5):
        line(c, [(-190, 4 - i * 38), (0, -60 - i * 34), (190, 4 - i * 38)], ANYAM2, 5, .75)
    for x in (-120, -74, -30, 30, 74, 120):
        line(c, [(0, -172), (x * 1.4, -20)], ANYAM2, 4, .55)
    box(c, 30, -190, 160, 200, "#7A5A2A", 0, .13)
    c.restore()
    c.new_path()
    line(c, [(-7, -164), (0, -174), (7, -164)], ANYAM2, 9)


def kemeja(c, belakang):
    """A faded work shirt, two buttons open, a small towel over one shoulder."""
    if belakang:
        return
    poly(c, [(-26, 0), (26, 0), (0, 62)], KULIT)
    for q in (-1, 1):
        poly(c, [(q * 20, 0), (q * 48, 2), (q * 30, 54), (q * 6, 58)], "#7F9A8C")
    line(c, [(0, 60), (0, 240)], "#5E7A6D", 5)
    for i in range(3):
        el(c, 0, 92 + i * 46, 5, 5, "#F2E9D2")
    poly(c, [(-88, 0), (-44, 0), (-40, 120), (-84, 124)], "#F2E9D2")
    for y in (92, 106):
        line(c, [(-86, y + 2), (-40, y)], "#C4515A", 5)


VARIAN = {
    "biasa": dict(kulit=KULIT, bayang=BAYANG, baju="#6F8F80", baju2="#5E7A6D", celana="#4C4A52",
                  T=206, w=84, kaki=192, dewasa=True, rambut=caping, motif=kemeja),
}
SUARA = {"piper": dict(nada=-2, tempo=.94), "gemini": dict(voice="Algieba")}
