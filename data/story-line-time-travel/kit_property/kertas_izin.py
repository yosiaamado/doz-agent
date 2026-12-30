from engine.gambar import *

OPSI = dict(tanda=1, jari="", rebah=0)


def gambar(c, t, o):
    """Wulan's permission: CAK GPT, BUATAN WULAN, and her signature (`tanda` 0 to 1 writes it); `rebah` 1: it lies on a table. Origin: the centre; 460 x 600."""
    if o["rebah"]:
        c.transform(cr.Matrix(1, 0, -.25, 1 - .74 * o["rebah"], 0, 0))
    box(c, -222, -290, 460, 600, "#000000", 6, .16)
    box(c, -230, -300, 460, 600, "#FFFDF6", 6)
    box(c, -230, -300, 460, 104, "#2F7F77", 6)
    text(c, "SURAT IZIN", 0, -224, 66, "#FFF9EC")
    text(c, "CAK GPT", 0, -112, 84, "#24304F")
    text(c, "BUATAN WULAN", 0, -42, 52, "#D9432F")
    for i in range(3):
        box(c, -176, 6 + i * 36, (352, 320, 236)[i], 11, "#C9C2B0", 5)
    line(c, [(-150, 226), (150, 226)], "#8A7A5A", 5)
    p = [(-116, 150), (-100, 206), (-82, 164), (-66, 206), (-46, 146), (-38, 200), (-22, 184), (-14, 206), (2, 180), (8, 130), (14, 204),
         (28, 180), (46, 176), (42, 204), (58, 178), (68, 206), (76, 182), (90, 204), (130, 186)]
    u = cl(o["tanda"]) * (len(p) - 1)
    i = int(u)
    if u > 0:
        q = p[:i + 1]
        if i < len(p) - 1:
            q = q + [(lerp(p[i][0], p[i + 1][0], u - i), lerp(p[i][1], p[i + 1][1], u - i))]
        line(c, q, "#24509E", 9)
    if o["jari"]:
        for y in (120, 152, 184, 216):
            line(c, [(262, y), (196, y - 5)], o["jari"], 29)
