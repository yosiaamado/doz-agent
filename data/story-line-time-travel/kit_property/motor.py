from engine.gambar import *

OPSI = dict(warna="#E8743B", jalan=0, hadap="kanan", lampu=0, butut=False, asap=0, penunggang="", boncengan=False, penumpang="")


def _butut(c):
    """Rust, tape and a dent: Dito's old one."""
    for x, y, a, b in ((-110, -74, 26, 13), (96, -76, 13, 24), (8, -30, 24, 9)):
        el(c, x, y, a, b, "#A5603A", .9)
    c.save()
    c.translate(-28, -78)
    c.rotate(-.5)
    box(c, -34, -8, 68, 16, "#E4DCC8", 3)
    c.rotate(1.1)
    box(c, -34, -8, 68, 16, "#D3C9B0", 3)
    c.restore()


def _kaki(c, warna, x=0):
    """The rider's near leg, over the frame; the rider is a character listed before this item."""
    line(c, [(x - 66, -118), (x + 24, -98)], warna, 54)
    line(c, [(x + 24, -98), (x + 4, -4)], warna, 44)
    line(c, [(x, 14), (x + 34, 16)], "#3B2A2A", 25)


def gambar(c, t, o):
    if o["hadap"] == "kiri":
        c.scale(-1, 1)
    if o["lampu"] > 0:
        grad(c, 140, 0, 760, 0, [(0, ("#FFE9A8", .34 * o["lampu"])), (.55, ("#FFE9A8", .13 * o["lampu"])), (1, ("#FFE9A8", 0))])
        c.move_to(140, -160)
        for q in ((140, -132), (760, 70), (760, -330)):
            c.line_to(*q)
        c.close_path()
        c.fill()
        glow(c, 146, -146, 210, "#FFE9A8", .95 * o["lampu"])
    s = o["_t"] * 14 * o["jalan"]
    for x in (-150, 150):
        el(c, x, 0, 66, 66, "#2B2B36")
        el(c, x, 0, 42, 42, "#B9BDC8")
        for i in range(3):
            a = s + i * pi / 3
            line(c, [(x - 40 * cos(a), -40 * sin(a)), (x + 40 * cos(a), 40 * sin(a))], "#7B8296", 6)
        el(c, x, 0, 12, 12, "#2B2B36")
    c.translate(0, -3 * abs(sin(o["_t"] * 20)) * o["jalan"])
    line(c, [(150, 0), (108, -150), (92, -196)], "#7B8296", 15)
    line(c, [(108, -200), (70, -206)], "#2B2B36", 15)
    poly(c, [(-176, -96), (-60, -112), (30, -52), (86, -56), (100, -160), (140, -118), (112, -20), (-40, -14), (-120, -40)], o["warna"])
    box(c, -40, -36, 90, 44, "#5B6275", 12)
    line(c, [(-20, 18), (-200, 12)], "#9A9AA6", 15)
    if o["boncengan"]:  # a long seat with a rail, room for a passenger
        line(c, [(-150, -70), (-236, -96), (-252, -128)], "#7B8296", 11)
        line(c, [(-252, -128), (-206, -150)], "#7B8296", 11)
        box(c, -240, -136, 230, 34, "#2B2B36", 16)
    box(c, -180, -136, 170, 34, "#2B2B36", 16)
    el(c, 134, -146, 20, 22, "#FFE9A8")
    line(c, [(94, -204), (84, -244)], "#7B8296", 6)
    el(c, 82, -252, 17, 13, "#7B8296")
    if o["butut"]:
        _butut(c)
    if o["penumpang"]:
        _kaki(c, o["penumpang"], -146)
    if o["penunggang"]:
        _kaki(c, o["penunggang"])
    if o["asap"] > 0:
        for x, y, n in ((-205, 6, 7), (10, -60, 7))[:1 + (o["asap"] > 1)]:  # exhaust; above 1 the engine smokes too
            for i in range(n):
                u = (o["_t"] * .75 + i / n) % 1
                el(c, x - 60 * u + 16 * sin(i * 2 + o["_t"] * 2), y - 250 * u, 20 + 50 * u, 20 + 44 * u, "#A9AFBD" if i % 2 else "#878D9E",
                   .85 * min(1, o["asap"]) * (1 - u))
