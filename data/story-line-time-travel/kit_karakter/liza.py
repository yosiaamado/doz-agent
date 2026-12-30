from engine.gambar import *

KULIT = "#D99F6C"


def rambut(c, belakang):
    """Straight black hair to the shoulders with a fringe, a yellow headband, round earrings."""
    if belakang:
        box(c, -108, -104, 216, 150, "#1F1A24", 74)
        return
    el(c, 0, 0, 94, 90, KULIT)
    c.new_path()
    c.move_to(-94, 64)
    c.curve_to(-126, -70, -72, -116, 0, -114)
    c.curve_to(72, -116, 126, -70, 94, 64)
    c.curve_to(94, 0, 88, -26, 74, -38)
    c.line_to(-74, -38)
    c.curve_to(-88, -26, -94, 0, -94, 64)
    col(c, "#1F1A24")
    c.fill()
    for i in range(6):
        el(c, -62 + i * 25, -40, 15, 12, "#1F1A24")
    line(c, [(-88, -56), (-46, -92), (0, -102), (46, -92), (88, -56)], "#FFD84D", 17)
    for q in (-1, 1):
        c.new_path()
        c.arc(q * 94, 52, 12, 0, 2 * pi)
        garis(c, "#F0B429", 5)


def belakang_rambut(c):
    for q in (-1, 1):  # beside the neck, not across it
        box(c, q * 86 - 28, -60, 56, 200, "#1F1A24", 28)


def kaus(c, belakang):
    """Striped T-shirt with a small sun."""
    for i in range(7):
        box(c, -140, 30 + i * 44, 280, 18, "#FFF3DB")
    if not belakang:
        el(c, 0, 116, 44, 44, "#E8604C")
        for i in range(8):
            a = i * pi / 4
            line(c, [(24 * cos(a), 116 + 24 * sin(a)), (35 * cos(a), 116 + 35 * sin(a))], "#FFD84D", 7)
        el(c, 0, 116, 18, 18, "#FFD84D")


VARIAN = {
    "biasa": dict(kulit=KULIT, bayang="#BA8152", baju="#E8604C", baju2="#C94C3B", celana="#3E5077", w=74, T=204, kaki=190,
                  dewasa=True, bulu_mata=True, rambut=rambut, sanggul=belakang_rambut, motif=kaus),
}
SUARA = {"piper": dict(nada=5, tempo=1.08), "gemini": dict(voice="Zephyr")}
