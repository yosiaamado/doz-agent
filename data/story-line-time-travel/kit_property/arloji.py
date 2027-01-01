from engine.gambar import *

OPSI = dict(putaran=0, tahun="2025", nyala=0, gores=False, balik=0, tali=True, jam="", detik=-1)


def _belakang(c):
    """Locked lid: a keyhole in the middle, four screws."""
    el(c, 0, 0, 150, 150, "#D99E25")
    el(c, 0, 0, 130, 130, "#F0B429")
    el(c, 0, 0, 112, 112, "#C98F2B")
    el(c, 0, 0, 106, 106, "#E6AE3A")
    for i in range(4):
        a = pi / 4 + i * pi / 2
        x, y = 122 * cos(a), 122 * sin(a)
        el(c, x, y, 9, 9, "#A9741F")
        line(c, [(x - 5, y - 3), (x + 5, y + 3)], "#6E4A12", 3)
    c.new_path()
    c.arc(0, 0, 78, pi * 1.05, pi * 1.45)
    garis(c, "#FFE08A", 7, .8)
    el(c, 0, 0, 44, 44, "#C98F2B")
    el(c, 0, -9, 17, 17, "#2A1B1E")
    poly(c, [(-9, -4), (9, -4), (15, 32), (-15, 32)], "#2A1B1E")


def gambar(c, t, o):
    if o["nyala"] > 0:
        glow(c, 0, 0, 340, "#6FE3FF", .7 * o["nyala"])
    if o["balik"] > 0:  # turning over: narrow in the middle, then the other side
        c.scale(max(.04, abs(cos(pi * o["balik"]))), 1)
    for q in (-1, 1) if o["tali"] else ():
        poly(c, [(-62, q * 120), (62, q * 120), (48, q * 270), (-48, q * 270)], "#7A4B34")
        for i in range(3):
            el(c, 0, q * (170 + i * 32), 7, 7, "#5A3525")
    box(c, 138, -20, 30, 40, "#C98F2B", 8)
    if o["balik"] > .5:
        return _belakang(c)
    el(c, 0, 0, 150, 150, "#F0B429")
    el(c, 0, 0, 128, 128, "#FFF9EC")
    for i in range(12):
        a = i * pi / 6
        line(c, [(104 * cos(a), 104 * sin(a)), ((92 if i % 3 else 84) * cos(a), (92 if i % 3 else 84) * sin(a))], TINTA, 5 if i % 3 else 9)
    def layar_tahun():
        if str(o["tahun"]) == "":  # a plain watch
            return
        box(c, -46, 28, 92, 40, "#23233A", 8)
        text(c, str(o["tahun"]), 0, 58, 30, "#6FE3FF")

    j, m = -1.0, .5
    if o["jam"]:
        a, b = str(o["jam"]).split(".")
        j, m = (int(a) % 12 + int(b) / 60) * pi / 6, int(b) * pi / 30
    else:
        layar_tahun()
    for panjang, tebal, laju, mula in ((56, 12, 1 / 12, j), (84, 8, 1, m)):
        a = mula + o["putaran"] * laju * 2 * pi
        line(c, [(0, 0), (panjang * sin(a), -panjang * cos(a))], "#D9432F" if laju == 1 else TINTA, tebal)
    if o["detik"] >= 0:  # a thin second hand: the watch runs, the time stays the same
        a = o["detik"] * pi / 30
        line(c, [(-30 * sin(a), 30 * cos(a)), (100 * sin(a), -100 * cos(a))], TINTA, 4)
    if o["jam"]:  # the year stays readable whatever the time
        layar_tahun()
    el(c, 0, 0, 11, 11, TINTA)
    if o["gores"]:  # the scratch across the rim at two o'clock: how this watch is recognised
        line(c, [(82, -122), (98, -92), (118, -84)], "#7A4B12", 8)
        line(c, [(98, -92), (92, -70)], "#7A4B12", 6)
        line(c, [(86, -121), (102, -93), (118, -88)], "#FFF3C4", 3)
