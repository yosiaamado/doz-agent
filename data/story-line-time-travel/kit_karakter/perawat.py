from engine.gambar import *

KULIT, BAYANG = "#D9A074", "#BC8258"


def kerudung(c, belakang):
    """White headscarf, the face an oval in it."""
    if belakang:
        el(c, 0, 0, 106, 108, "#F4F7F5")
        return
    c.save()
    c.new_path()
    c.set_fill_rule(cr.FILL_RULE_EVEN_ODD)
    c.save()
    c.translate(0, 2)
    c.scale(108, 112)
    c.arc(0, 0, 1, 0, 2 * pi)
    c.restore()
    c.new_sub_path()
    c.save()
    c.translate(0, 16)
    c.scale(76, 74)
    c.arc(0, 0, 1, 0, 2 * pi)
    c.restore()
    col(c, "#F4F7F5")
    c.fill()
    c.restore()
    c.new_path()
    c.move_to(-70, -34)
    c.curve_to(-40, -74, 40, -74, 70, -34)
    garis(c, "#CFDAD5", 5)


def seragam(c, belakang):
    if belakang:
        return
    poly(c, [(-64, 0), (64, 0), (46, 70), (0, 92), (-46, 70)], "#F4F7F5")  # the scarf falls over the chest
    line(c, [(-46, 70), (0, 92), (46, 70)], "#CFDAD5", 5)
    line(c, [(0, 96), (0, 250)], "#4FA08F", 5)
    box(c, 22, 112, 44, 30, "#FFF9EC", 5)
    box(c, 28, 120, 30, 5, "#2E8F7B", 2)
    box(c, 28, 130, 20, 5, "#A9B4BC", 2)


VARIAN = {"seragam": dict(kulit=KULIT, bayang=BAYANG, baju="#6FC0AE", baju2="#4FA08F", celana="#4FA08F", T=206, w=76, kaki=190,
                          dewasa=False, bulu_mata=True, rambut=kerudung, motif=seragam)}
SUARA = {"piper": dict(nada=2), "gemini": dict(voice="Leda")}
