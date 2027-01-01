from engine.gambar import *

KULIT, BAYANG, COKLAT = "#D99A68", "#BC7D4E", "#3E2723"


def _depan(c):
    """Centre parting, the same dark brows and skin as her brother Arga."""
    el(c, 0, 0, 94, 90, KULIT)
    for q in (-1, 1):
        c.new_path()
        c.move_to(q * 2, -78)
        c.curve_to(q * 40, -64, q * 78, -40, q * 88, 24)
        c.curve_to(q * 122, -30, q * 108, -116, 0, -114)
        c.close_path()
        col(c, COKLAT)
        c.fill()


def ikat(c, belakang):
    if belakang:
        el(c, 0, -4, 97, 94, COKLAT)
        line(c, [(0, 60), (10, 150)], COKLAT, 46)
        return
    _depan(c)
    line(c, [(-44, -96), (-70, -66)], "#8D8488", 5)
    for q in (-1, 1):
        line(c, [(q * 26, 32), (q * 45, 34)], BAYANG, 4, .7)


def kuncir(c):
    c.new_path()
    c.move_to(74, 20)
    c.curve_to(140, 50, 128, 130, 96, 168)
    c.curve_to(84, 130, 78, 90, 60, 60)
    c.close_path()
    col(c, COKLAT)
    c.fill()
    el(c, 92, 52, 15, 13, "#D9432F")


def gerai(c, belakang):
    if belakang:
        box(c, -108, -104, 216, 280, COKLAT, 90)
        return
    _depan(c)
    c.new_path()
    c.arc(0, 0, 98, pi * 1.16, pi * 1.84)
    garis(c, "#F0B429", 15)


def gerai_belakang(c):
    for q in (-1, 1):  # beside the neck, not across it
        box(c, q * 84 - 30, -60, 60, 226, "#33201C", 30)


def kardigan(c, belakang):
    if not belakang:
        poly(c, [(-32, 0), (32, 0), (22, 260), (-22, 260)], "#FFF3DB")


def kaus(c, belakang):
    if not belakang:
        for i in range(5):
            box(c, -140, 50 + i * 44, 280, 16, "#FFF3DB", 0, .8)


def _baju_hamil(c, rx, ry, cy, badan=True):
    """Her long striped shirt over a round belly, clipped to both together."""
    w, T = 76, 215
    c.new_path()
    if badan:
        c.move_to(-w * .5, 2)
        c.curve_to(-w * 1.05, 6, -w * 1.12, 30, -w * 1.1, 60)
        c.line_to(-w * 1.12, T + 34)
        c.curve_to(-w * .6, T + 52, w * .6, T + 52, w * 1.12, T + 34)
        c.line_to(w * 1.1, 60)
        c.curve_to(w * 1.12, 30, w * 1.05, 6, w * .5, 2)
        c.curve_to(w * .25, 22, -w * .25, 22, -w * .5, 2)
        c.close_path()
    c.new_sub_path()
    c.save()
    c.translate(0, cy)
    c.scale(rx, ry)
    c.arc_negative(0, 0, 1, 2 * pi, 0)  # the same way round as the body, or the overlap would be a hole
    c.restore()
    c.clip()
    box(c, -200, 0, 400, 340, "#4E8FB8")
    for i in range(7):
        y = 40 + i * 38
        v = (y - cy) / ry
        b = 34 * (1 - v * v) ** .5 if abs(v) < 1 else 0
        c.new_path()
        c.move_to(-rx - 30, y)
        c.curve_to(-rx * .6, y + b * 1.5, rx * .6, y + b * 1.5, rx + 30, y)
        garis(c, "#FFF3DB", 15, .8)
    el(c, -rx * .3, cy - ry * .4, rx * .4, ry * .3, "#FFFFFF", .16)
    for k in range(9):  # soft shade where the belly turns under
        c.new_path()
        c.save()
        c.translate(0, cy)
        c.scale(rx - 2 - k * 4, ry - 2 - k * 4)
        c.arc(0, 0, 1, pi * (.06 + k * .01), pi * (.94 - k * .01))
        c.restore()
        garis(c, "#1F4560", 9, .1)


def _hamil(rx, ry, cy):
    """Expecting: a round belly that reaches past the waist. It widens the clip of the body, so arms and hands still lie on top of it.
    Not inside a `foto` or a call circle, which would have to cut the belly: there `muda` with the property `perut`."""
    def motif(c, belakang):
        c.reset_clip()
        _baju_hamil(c, rx, ry, cy)
    return motif


def seragam(c, belakang):
    if belakang:
        return
    for q in (-1, 1):
        poly(c, [(0, 22), (q * 42, 0), (q * 36, 42)], "#E4EAF0")
    poly(c, [(-10, 24), (10, 24), (15, 126), (0, 146), (-15, 126)], "#6F7787")
    box(c, 28, 72, 32, 36, "#F0B429", 5)


_D = dict(kulit=KULIT, bayang=BAYANG, w=76, T=215, kaki=185, dewasa=True, bulu_mata=True, celana="#4B4038")
VARIAN = {
    "ibu_nala": dict(_D, baju="#C46A86", baju2="#A8536F", rambut=ikat, sanggul=kuncir, motif=kardigan),
    "sekolah": dict(_D, baju="#FFFFFF", baju2="#D5DDE6", celana="#7B8494", rambut=gerai, sanggul=gerai_belakang, motif=seragam),
    "hamil": dict(_D, baju="#4E8FB8", baju2="#3F789C", rambut=gerai, sanggul=gerai_belakang, motif=_hamil(103, 82, 150)),
    "hamil_tua": dict(_D, baju="#4E8FB8", baju2="#3F789C", rambut=gerai, sanggul=gerai_belakang, motif=_hamil(128, 104, 152)),
    "muda": dict(_D, baju="#4E8FB8", baju2="#3F789C", rambut=gerai, sanggul=gerai_belakang, motif=kaus),
}
SUARA = {"piper": dict(nada=4, tempo=1.02), "gemini": dict(voice="Aoede"),
         "varian": {"muda": {"piper": dict(nada=5, tempo=1.08)}}}
