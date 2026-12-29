from engine.gambar import *

OPSI = dict(sisi="depan", orang=0, macet=0)


def _orang(c, x):
    """Somebody, anybody: a plain figure."""
    box(c, x - 58, -196, 116, 150, "#3E4358", 44)
    el(c, x, -244, 54, 54, "#F6E7C8")
    box(c, x - 54, -304, 108, 50, "#3E4358", 26)


def gambar(c, t, o):
    """Guard's screen with the lift camera, seen from its ceiling corner. Origin: middle of the screen's foot; 520 x 440."""
    if o["sisi"] == "belakang":
        box(c, -26, -60, 52, 54, "#3A3F4E")
        box(c, -80, -12, 160, 14, "#3A3F4E", 7)
        box(c, -150, -230, 300, 186, "#4A5070", 16)
        el(c, 0, -138, 16, 16, "#6E7690")
        return
    box(c, -34, -50, 68, 44, "#3A3F4E")
    box(c, -110, -12, 220, 16, "#3A3F4E", 8)
    box(c, -260, -440, 520, 396, "#24273A", 22)
    c.save()
    rr(c, -240, -420, 480, 356, 10)
    c.clip()
    box(c, -240, -420, 480, 356, "#5D6478")
    poly(c, [(-240, -420), (240, -420), (176, -170), (-176, -170)], "#D9B36A")  # back wall, floor and sides of the car
    poly(c, [(-176, -170), (176, -170), (240, -64), (-240, -64)], "#A98B63")
    poly(c, [(-240, -420), (-176, -400), (-176, -170), (-240, -64)], "#C79A4E")
    poly(c, [(240, -420), (176, -400), (176, -170), (240, -64)], "#C79A4E")
    line(c, [(-176, -250), (176, -250)], "#A9803F", 8)
    n = o["orang"]
    for i in range(2):
        if n > i:
            _orang(c, (-86, 86)[i])
    o["_isi"](c)
    box(c, -240, -420, 480, 356, "#24405E", 0, .16)
    for i in range(12):  # scan lines
        box(c, -240, -420 + i * 30, 480, 3, "#000000", 0, .1)
    if o["macet"] and sin(o["_t"] * 9) > -.4:
        box(c, -240, -420, 480, 356, "#D9432F", 0, .28)
    c.restore()
    el(c, -212, -396, 9, 9, "#FF6B57", 1 if sin(o["_t"] * 5) > 0 else .3)
    text(c, "KAMERA LIFT", -194, -384, 32, "#FFF9EC", rata="l", tepi="#24273A", tebal_tepi=7)
    if o["macet"]:
        w = lebar_teks(c, "MACET", 78) + 44
        box(c, -w / 2, -190, w, 92, "#D9432F", 14)
        text(c, "MACET", 0, -116, 78, "#FFF9EC")
