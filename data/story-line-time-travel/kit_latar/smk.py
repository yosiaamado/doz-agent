from engine.gambar import *

OPSI = dict(bagian="kelas", plang="KELAS KOMPUTER")


def _komputer(c, x, y):
    """A desk against the wall with a monitor on it. (x, y) is the middle of the desk top."""
    box(c, x - 70, y - 118, 140, 96, "#2B2E3F", 9)
    box(c, x - 61, y - 109, 122, 78, "#6FA8D8", 4)
    for i, w in enumerate((70, 92, 50)):
        box(c, x - 50, y - 98 + i * 20, w, 8, "#DCEBF5", 3)
    box(c, x - 12, y - 24, 24, 20, "#2B2E3F")
    box(c, x - 34, y - 7, 68, 8, "#2B2E3F", 3)


def _ruang(c):
    penuh(c, "#EEF1E4")
    box(c, -600, 640, 3200, 240, "#9CC4AC")
    box(c, -600, 632, 3200, 12, "#7FAA92")
    for x in (170, 1450):  # windows to the school yard
        box(c, x - 12, 188, 324, 364, "#FFFDF6", 6)
        box(c, x, 200, 300, 340, "#A9DCF0")
        c.save()
        c.rectangle(x, 200, 300, 340)
        c.clip()
        for a, b, r in ((60, 470, 90), (170, 500, 110), (270, 460, 80)):
            el(c, x + a, b, r, r * .9, "#6FB56A")
        box(c, x + 160, 440, 16, 120, "#8E6A4C")
        c.restore()
        box(c, x + 144, 200, 12, 340, "#FFFDF6")
        box(c, x, 352, 300, 10, "#FFFDF6")
    for x0, x1 in ((-560, 560), (1370, 2500)):  # a row of computers on each side
        for x in range(x0 + 100, x1, 200):
            _komputer(c, x, 744)
        box(c, x0, 744, x1 - x0, 24, "#C99763", 5)
        box(c, x0 + 8, 768, x1 - x0 - 16, 112, "#B08050")
        for x in range(x0 + 200, x1 - 40, 200):
            box(c, x - 3, 768, 6, 112, "#8E6440")
    box(c, -600, 880, 3200, 1100, "#D9CDB8")
    for y in (950, 1050, 1190, 1380):
        line(c, [(-600, y), (2600, y)], "#C7B99F", 4)
    for i in range(-4, 16):
        line(c, [(960 + (i * 200 - 960) * .8, 880), (i * 200, 1700)], "#C7B99F", 4)
    box(c, -600, 870, 3200, 12, "#7FAA92")


def lapis(o):
    """`kelas`: the computer room. `lorong`: the corridor outside it; characters with `lapis: 1` are inside, behind the window."""
    if o["bagian"] == "kelas":
        return [dict(gambar=_ruang)]

    def dalam(c):
        c.save()
        c.translate(1150 - 960 * .8, 60)
        c.scale(.8, .8)
        _ruang(c)
        c.restore()

    def dinding(c):
        c.new_path()
        c.rectangle(-700, -900, 3400, 1780)
        c.rectangle(1410, 226, -510, 430)
        c.set_fill_rule(cr.FILL_RULE_EVEN_ODD)
        col(c, "#F2E3BE")
        c.fill()
        c.set_fill_rule(cr.FILL_RULE_WINDING)
        box(c, -600, 700, 3200, 180, "#5E9A86")
        box(c, -600, 692, 3200, 12, "#4A8371")
        poly(c, [(900, 226), (1010, 226), (900, 480)], "#FFFFFF", .16)
        for q in ((884, 210, 542, 18), (884, 650, 542, 26), (884, 210, 18, 460), (1408, 210, 18, 460), (1316, 226, 12, 430)):
            box(c, *q, "#8E5836", 3)
        if o["plang"]:
            w = lebar_teks(c, str(o["plang"]), 40) + 50
            box(c, 1155 - w / 2, 706, w, 66, "#24304F", 8)
            text(c, str(o["plang"]), 1155, 753, 40, "#FFF9EC")
        box(c, 200, 190, 300, 690, "#8E5836", 4)
        box(c, 216, 206, 268, 674, "#B9774A")
        el(c, 456, 560, 14, 14, "#F0B94F")
        box(c, 560, 330, 200, 150, "#C99763", 6)  # notice board
        for x, y, w, h, a in ((578, 346, 66, 84, "#FFFDF6"), (656, 352, 84, 60, "#FFD84D"), (662, 424, 66, 42, "#8FC7D8")):
            box(c, x, y, w, h, a, 3)
        box(c, -600, 880, 3200, 1100, "#CFC0A6")
        for y in (950, 1050, 1190, 1380):
            line(c, [(-600, y), (2600, y)], "#BDAC8E", 4)
        for i in range(-4, 16):
            line(c, [(960 + (i * 200 - 960) * .8, 880), (i * 200, 1700)], "#BDAC8E", 4)
        box(c, -600, 870, 3200, 12, "#4A8371")

    return [dict(gambar=dalam), dict(gambar=dinding)]
