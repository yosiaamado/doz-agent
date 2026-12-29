from engine.gambar import *

OPSI = dict(buka=True, waktu="siang", jam="10.00", gagang="kiri", luar="siang")


def _jarum(c, jam):
    """Hands of the wall clock at `jam`."""
    j, m = (int(x) for x in str(jam).replace(":", ".").split("."))
    a, b = (j % 12 + m / 60) * pi / 6, m * pi / 30
    line(c, [(940, 176), (940 + 34 * sin(b), 176 - 34 * cos(b))], TINTA, 6)
    line(c, [(940, 176), (940 + 23 * sin(a), 176 - 23 * cos(a))], TINTA, 7)


def lapis(o):
    malam = o["waktu"] == "malam"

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
        grad(c, 0, 166, 0, 444, [(0, "#101938"), (1, "#33406F")] if malam else [(0, "#8FD3EC"), (1, "#E9F6E4")])
        c.rectangle(516, 166, 298, 278)
        c.fill()
        if malam:
            el(c, 742, 226, 22, 22, "#F3EBCB")
        el(c, 560, 450, 90, 70, "#22413F" if malam else "#57A96C")
        el(c, 760, 460, 110, 90, "#1B3436" if malam else "#3E8E57")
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
        # wall clock; a framed cap
        el(c, 940, 176, 52, 52, "#7A4B34")
        el(c, 940, 176, 43, 43, "#FFF9EC")
        _jarum(c, o["jam"])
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
            if o["luar"] == "malam":
                grad(c, 0, y, 0, y + h, [(0, ("#0B1230", .96)), (.6, ("#1B2450", .84)), (1, ("#22305A", .8))])
                c.rectangle(x, y, w, h)
                c.fill()
                el(c, x + 250, y + 74, 24, 24, "#F3EBCB")
                box(c, x + 140, y + 320, 90, 100, "#F5C35B", 0, .8)
            c.restore()
            poly(c, [(x + w, y), (x + w + 110, y - 34), (x + w + 110, y + h + 52), (x + w, y + h)], "#A96B42")
            el(c, x + w + 92, y + 340, 10, 13, "#F0B429")
            if o["luar"] != "malam":
                poly(c, [(x, 876), (x + w, 876), (x + w - 200, 1330), (x - 480, 1330)], "#FFF1B8", .34)
        else:
            box(c, x, y, w, h, "#A96B42", 4)
            for i in (0, 1):
                box(c, x + 34, y + 44 + i * 300, w - 68, 250, "#8E5836", 6)
            el(c, x + (34 if o["gagang"] == "kiri" else w - 34), y + 330, 12, 15, "#F0B429")
        if malam:  # dark outside the lamp over her table
            c.rectangle(-600, -700, 3200, 2600)
            col(c, "#1B1E3C", .5)
            c.fill()
            glow(c, 860, 520, 980, "#FFD08A", .5)
            line(c, [(860, -700), (860, 20)], "#2A2230", 6)
            poly(c, [(800, 74), (920, 74), (890, 14), (830, 14)], "#2F8078")
            el(c, 860, 76, 58, 12, "#FFF1C4")

    return [dict(gambar=ruang)]
