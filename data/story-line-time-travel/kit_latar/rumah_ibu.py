from engine.gambar import *

OPSI = dict(buka=True)


def lapis(o):
    def ruang(c):
        penuh(c, "#F2D9A8")
        box(c, -600, 560, 3200, 320, "#8DBBA6")
        box(c, -600, 552, 3200, 14, "#5F927D")
        for i in range(-3, 18):
            box(c, i * 130 - 200, 572, 5, 290, "#5F927D", 0, .35)
        box(c, -600, 868, 3200, 1100, "#C97B5A")
        for i in range(-6, 24):  # floor tiles
            line(c, [(i * 130, 884), (i * 130 + (i * 130 - 960) * 1.15, 1900)], "#A85F42", 5, .6)
        for y in (884, 940, 1020, 1130, 1280, 1480):
            line(c, [(-600, y), (2600, y)], "#A85F42", 5, .6)
        box(c, -600, 852, 3200, 22, "#5F927D")
        # window with curtains
        box(c, 500, 150, 330, 310, "#8E5836", 6)
        grad(c, 0, 166, 0, 444, [(0, "#8FD3EC"), (1, "#E9F6E4")])
        c.rectangle(516, 166, 298, 278)
        c.fill()
        el(c, 560, 450, 90, 70, "#57A96C")
        el(c, 760, 460, 110, 90, "#3E8E57")
        box(c, 516, 420, 298, 24, "#F2D9A8")
        box(c, 660, 160, 10, 290, "#8E5836")
        for x, q in ((504, 1), (826, -1)):
            c.new_path()
            c.move_to(x, 156)
            c.line_to(x + q * 96, 156)
            c.curve_to(x + q * 88, 270, x + q * 34, 330, x + q * 30, 456)
            c.line_to(x, 456)
            c.close_path()
            col(c, "#FFF3DB")
            c.fill()
            for i in range(3):
                line(c, [(x + q * (18 + i * 24), 162), (x + q * (10 + i * 9), 440)], "#E3CFA4", 4)
        box(c, 480, 140, 370, 16, "#7A4B34", 8)
        # wall clock, ten o'clock; a framed cap
        el(c, 940, 176, 52, 52, "#7A4B34")
        el(c, 940, 176, 43, 43, "#FFF9EC")
        line(c, [(940, 176), (940, 142)], TINTA, 6)
        line(c, [(940, 176), (921, 163)], TINTA, 7)
        box(c, 1090, 240, 150, 180, "#8E5836", 6)
        box(c, 1102, 252, 126, 156, "#CDE3EE")
        el(c, 1165, 348, 34, 36, "#D99A68")
        box(c, 1120, 380, 90, 28, "#2B2E42", 10)
        poly(c, [(1113, 314), (1165, 294), (1217, 314), (1165, 334)], "#33364C")
        # the door to the alley
        x, y, w, h = 1290, 230, 330, 640
        box(c, x - 24, y - 24, w + 48, h + 24, "#7A4B34", 6)
        if o["buka"]:
            grad(c, 0, y, 0, y + h, [(0, "#5FBBE0"), (.6, "#CDEBEA"), (1, "#FFE9B8")])
            c.rectangle(x, y, w, h)
            c.fill()
            c.save()
            c.rectangle(x, y, w, h)
            c.clip()
            box(c, x + 90, y + 230, 260, 330, "#E9B08A")
            poly(c, [(x + 40, y + 240), (x + 130, y + 120), (x + 420, y + 120), (x + 420, y + 240)], "#A8452F")
            box(c, x + 140, y + 320, 90, 100, "#8FC7D8")
            el(c, x + 40, y + 500, 90, 110, "#3E8E57")
            box(c, x, y + 540, w, 120, "#C9A878")
            c.restore()
            poly(c, [(x + w, y), (x + w + 110, y - 34), (x + w + 110, y + h + 52), (x + w, y + h)], "#A96B42")
            el(c, x + w + 92, y + 340, 10, 13, "#F0B429")
            poly(c, [(x, 876), (x + w, 876), (x + w - 200, 1330), (x - 480, 1330)], "#FFF1B8", .34)
        else:
            box(c, x, y, w, h, "#A96B42", 4)

    return [dict(gambar=ruang)]
