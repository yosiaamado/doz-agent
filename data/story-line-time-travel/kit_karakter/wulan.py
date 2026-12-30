from engine.gambar import *


KULIT = "#D99F6E"


def ekor(c):
    """The ponytail, behind her head."""
    c.new_path()
    c.move_to(40, -96)
    c.curve_to(150, -128, 176, -20, 128, 92)
    c.curve_to(118, 116, 96, 104, 98, 78)
    c.curve_to(104, 10, 92, -30, 52, -50)
    c.close_path()
    col(c, "#33201C")
    c.fill()
    el(c, 74, -82, 25, 23, "#FFD84D")


def rambut(c, belakang):
    if belakang:
        el(c, 0, -4, 98, 96, TINTA)
        el(c, 0, -66, 34, 30, "#FFD84D")
        c.new_path()
        c.move_to(-30, -70)
        c.curve_to(-62, 10, -40, 90, 0, 128)
        c.curve_to(40, 90, 62, 10, 30, -70)
        col(c, "#33201C")
        c.fill()
        return
    c.new_path()  # smooth hair pulled back, a side fringe
    c.move_to(-98, 16)
    c.curve_to(-112, -84, -56, -112, 0, -110)
    c.curve_to(58, -112, 112, -84, 98, 16)
    c.curve_to(92, -20, 84, -36, 70, -50)
    c.curve_to(20, -30, -20, -44, -44, -66)
    c.curve_to(-60, -34, -88, -20, -98, 16)
    col(c, TINTA)
    c.fill()
    line(c, [(-62, -70), (-34, -84)], "#E8547C", 10)


def seragam(c, belakang):
    """SMK uniform: white shirt with a collar, grey tie, a long grey skirt to the ankles."""
    box(c, -160, 186, 320, 240, "#7C8596")
    for i in range(-3, 4):
        line(c, [(i * 24, 200), (i * 31, 420)], "#697284", 5)
    box(c, -160, 180, 320, 17, "#33364C")
    if belakang:
        return
    box(c, -9, 180, 18, 17, "#F0B94F", 3)
    poly(c, [(-22, 0), (22, 0), (0, 40)], KULIT)
    poly(c, [(-11, 34), (11, 34), (18, 146), (0, 168), (-18, 146)], "#5B6275")
    poly(c, [(-14, 26), (14, 26), (9, 48), (-9, 48)], "#474D5E")
    for q in (-1, 1):
        poly(c, [(0, 44), (q * 14, -4), (q * 48, 0), (q * 34, 48)], "#EDEADF")
    box(c, 28, 84, 34, 34, "#DAD6C8", 5)
    el(c, 45, 99, 10, 10, "#C4515A")


VARIAN = {"sekolah": dict(kulit=KULIT, bayang="#BA8050", baju="#FFFDF6", baju2="#DDD9CC", celana="#FFFDF6", w=68, T=318, kaki=40,
                          dewasa=False, gaun=True, bulu_mata=True, rambut=rambut, sanggul=ekor, motif=seragam)}
SUARA = {"piper": dict(nada=4, tempo=1.05), "gemini": dict(voice="Autonoe")}
