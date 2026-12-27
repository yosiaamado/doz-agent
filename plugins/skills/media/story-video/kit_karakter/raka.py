from engine.gambar import *


def rambut(c, belakang):
    if belakang:
        c.new_path()
        c.save()
        c.scale(1.03, 1)
        c.arc(0, -2, 95, 0, 2 * pi)
        c.restore()
        col(c, TINTA)
        c.fill()
        c.save()
        c.rectangle(-140, -190, 280, 120)
        c.clip()
        rambut(c, False)
        c.restore()
        return
    col(c, TINTA)
    c.new_path()
    c.move_to(-94, -8)
    c.curve_to(-108, -84, -52, -112, 0, -106)
    c.curve_to(56, -112, 104, -80, 94, -8)
    c.curve_to(84, -30, 78, -44, 58, -54)
    c.curve_to(40, -34, 14, -36, 2, -52)
    c.curve_to(-18, -32, -46, -34, -60, -52)
    c.curve_to(-78, -42, -86, -26, -94, -8)
    c.fill()
    for a, b, d in ((-22, -150, 20), (8, -162, 22), (36, -142, 18)):  # the three spikes
        c.new_path()
        c.move_to(a * .5 - d, -98)
        c.curve_to(a * .6 - d * .6, -125, a * .8, -140, a, b)
        c.curve_to(a + 4, -135, a * .6 + d, -120, a * .5 + d, -96)
        c.close_path()
        c.fill()


def kaus_bintang(c, belakang):
    if not belakang:
        el(c, 0, 76, 24, 24, "#FFF1D0")
        poly(c, [(0, 58), (6, 71), (20, 72), (9, 81), (13, 95), (0, 87), (-13, 95), (-9, 81), (-20, 72), (-6, 71)],
             "#F0B429")


_DASAR = dict(kulit="#E3A877", bayang="#C98A5B", celana="#34507A", rambut=rambut)
VARIAN = {
    "anak": dict(_DASAR, baju="#F07A3C", baju2="#D65F27", T=150, w=62, kaki=120, motif=kaus_bintang),
    "dewasa": dict(_DASAR, baju="#5E6C94", baju2="#4A567A", T=215, w=84, kaki=210, dewasa=True),
}
SUARA = {
    "piper": dict(nada=4.5, tempo=1.06),
    "gemini": dict(voice="Puck"),
    "varian": {"dewasa": {"piper": dict(nada=-1, tempo=1.0), "gemini": dict(voice="Umbriel")}},
}
