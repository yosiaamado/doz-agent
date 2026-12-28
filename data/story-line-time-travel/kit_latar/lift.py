from engine.gambar import *

OPSI = dict(luar="gelap")
_LUAR = {"gelap": ("#1B1824", "#2B2636"), "lobi": ("#E9DFC9", "#CDBFA8"), "ungu": ("#C9B4FF", "#7E5BEA"),
         "silau": ("#FFFDF2", "#FFF3CF")}


def lapis(o):
    terang, tepi = _LUAR[o["luar"]]

    def luar(c):
        penuh(c, tepi)
        if o["luar"] == "ungu":
            grad(c, 0, 60, 0, 1060, [(0, "#8A63F2"), (.55, "#D9C8FF"), (1, "#A78BFA")])
            penuh(c)
            glow(c, 960, 560, 460, "#FFFFFF", .8)
        elif o["luar"] == "gelap":
            for i in range(9):
                box(c, 620, 60 + i * 125, 680, 12, terang)
        else:
            box(c, -600, 860, 3200, 1000, terang)

    def kabin(c):
        c.push_group()
        penuh(c, "#5B4350")
        for x, w in ((330, 250), (1340, 250), (60, 250), (1610, 250)):  # wall panels
            box(c, x, -230, w, 1250, "#664C59", 10)
        box(c, -600, 1060, 3200, 900, "#3B2D38")
        for i in range(-6, 28):
            box(c, i * 120, 1060, 5, 900, "#33262F")
        box(c, -600, 1040, 3200, 20, "#46333F")
        for x, w in ((-600, 1176), (1344, 1300)):  # handrail on both sides
            box(c, x, 742, w, 24, "#D9B36A", 12)
            box(c, x, 760, w, 8, "#A9803F", 4)
        box(c, -600, -700, 3200, 440, "#46333F")
        box(c, 560, -300, 800, 34, "#FFF6CF", 17)
        box(c, 596, 14, 728, 1052, "#A9803F", 6)  # door frame
        box(c, 604, 22, 712, 1044, "#D9B36A", 4)
        c.set_operator(cr.OPERATOR_CLEAR)
        c.rectangle(640, 60, 640, 1000)
        c.fill()
        c.set_operator(cr.OPERATOR_OVER)
        c.pop_group_to_source()
        c.paint()
        box(c, 604, 1056, 712, 14, "#A9803F")
        glow(c, 960, -270, 900, "#FFF3C4", .16)

    return [dict(gambar=luar), dict(gambar=kabin)]
