from engine.gambar import *

OPSI = dict(warna="#2E4C8C", gelap="#223A6E", kilap=1)


def gambar(c, t, o):
    """Arga's shiny sedan from the side, nose to the right. Origin: the ground under its middle; about 660 x 210."""
    a, b = o["warna"], o["gelap"]
    el(c, 0, 0, 340, 18, "#000000", .22)
    c.new_path()  # cabin
    c.move_to(-190, -112)
    c.curve_to(-150, -196, -110, -208, -40, -208)
    c.curve_to(60, -208, 100, -190, 158, -112)
    c.close_path()
    col(c, a)
    c.fill()
    for p in ([(-160, -116), (-126, -178), (-104, -190), (-40, -190), (-40, -116)], [(-22, -116), (-22, -190), (36, -190), (74, -172), (122, -116)]):
        poly(c, p, "#CFE6EE")
    poly(c, [(-120, -116), (-92, -190), (-66, -190), (-94, -116)], "#FFFFFF", .6)
    poly(c, [(20, -116), (40, -188), (56, -182), (40, -116)], "#FFFFFF", .6)
    c.new_path()  # body
    c.move_to(-322, -52)
    c.curve_to(-330, -108, -290, -120, -190, -124)
    c.line_to(160, -124)
    c.curve_to(260, -118, 322, -104, 326, -58)
    c.line_to(322, -30)
    c.line_to(-318, -30)
    c.close_path()
    col(c, a)
    c.fill()
    box(c, -318, -56, 642, 28, b, 8)
    line(c, [(-300, -100), (296, -92)], "#FFFFFF", 7, .55 * o["kilap"])
    line(c, [(-32, -116), (-32, -58)], b, 5)
    for x in (-84, 62):
        box(c, x, -92, 34, 9, "#DDE4EA", 4)
    box(c, 288, -92, 36, 22, "#FFF3C4", 9)
    box(c, -324, -92, 26, 22, "#D9432F", 8)
    for x in (-196, 204):
        c.new_path()
        c.arc(x, -36, 60, pi, 2 * pi)
        c.close_path()
        col(c, "#1B2A4F")
        c.fill()
        el(c, x, -38, 46, 46, "#26262F")
        el(c, x, -38, 27, 27, "#D5DBE2")
        for i in range(5):
            r = i * 2 * pi / 5
            line(c, [(x, -38), (x + 22 * cos(r), -38 + 22 * sin(r))], "#8A93A5", 6)
    if o["kilap"]:
        u = (o["_t"] % 2.2) / 2.2
        s = max(.01, sin(pi * min(1, u * 2.4)))
        for x, y in ((-60, -204), (250, -112)):
            c.save()
            c.translate(x, y)
            c.scale(s, s)
            for r in (0, pi / 2):
                line(c, [(-20 * cos(r), -20 * sin(r)), (20 * cos(r), 20 * sin(r))], "#FFFFFF", 7)
            c.restore()
