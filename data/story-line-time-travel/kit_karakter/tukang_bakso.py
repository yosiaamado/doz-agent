from engine.gambar import *

KULIT, BAYANG = "#B87B4E", "#965F39"


def topi(c, belakang):
    if belakang:
        el(c, 0, -4, 97, 93, TINTA)
        el(c, 0, -34, 102, 78, "#D9432F")
        return
    el(c, 0, 0, 94, 90, KULIT)
    for q in (-1, 1):
        el(c, q * 90, -14, 12, 26, TINTA)
    c.new_path()  # cap
    c.move_to(-100, -34)
    c.curve_to(-104, -136, 104, -136, 100, -34)
    c.close_path()
    col(c, "#D9432F")
    c.fill()
    c.new_path()  # peak
    c.move_to(-108, -34)
    c.curve_to(-60, -66, 60, -66, 108, -34)
    c.curve_to(60, -22, -60, -22, -108, -34)
    col(c, "#A8322C")
    c.fill()
    el(c, 0, -84, 24, 20, "#FFF3DB")
    el(c, 0, -112, 9, 6, "#A8322C")
    c.new_path()  # moustache
    c.move_to(-38, 36)
    c.curve_to(-22, 18, -6, 24, 0, 31)
    c.curve_to(6, 24, 22, 18, 38, 36)
    c.curve_to(16, 35, 8, 37, 0, 37)
    c.curve_to(-8, 37, -16, 35, -38, 36)
    col(c, TINTA)
    c.fill()


def kaus(c, belakang):
    """White undershirt under an open striped shirt; the small towel lies on one shoulder."""
    if belakang:
        return
    poly(c, [(-32, 0), (32, 0), (38, 260), (-38, 260)], "#FFF9EC")
    c.new_path()
    c.arc(0, -2, 34, .1, pi - .1)
    garis(c, "#D8CDB8", 5)
    poly(c, [(-74, -4), (-22, -4), (-16, 118), (-70, 126)], "#FFFFFF")
    for y in (90, 104):
        line(c, [(-70, y + 4), (-17, y)], "#D9432F", 6)
    line(c, [(-44, 4), (-42, 84)], "#D8E0E6", 4)


VARIAN = {
    "biasa": dict(kulit=KULIT, bayang=BAYANG, baju="#7D8A4C", baju2="#667139", celana="#3A3F52", w=92, T=205, kaki=190,
                  dewasa=True, rambut=topi, motif=kaus),
}
SUARA = {"piper": dict(nada=-1, tempo=1.0), "gemini": dict(voice="Algieba")}
