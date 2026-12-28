from engine.gambar import *

OPSI = dict(waktu="siang", tahun="2015", kasur=True, kalender=True)
JENDELA = (1290, 170, 330, 320)
# wall, floor, skirting; sky from top to bottom; roof next door; light over the room and its strength
CAHAYA = {
    "siang": (("#A9D3C4", "#D9B98C", "#7DAE9C"), ("#8FD3EC", "#FFE9B8"), "#C5553A", ("#FFFFFF", 0)),
    "pagi": (("#CFE6D6", "#E8CBA0", "#9CC4B2"), ("#FFC9A8", "#FFF1C4"), "#D98A6A", ("#FFE9A8", .1)),
    "sore": (("#D9B88F", "#C98F5C", "#B08A62"), ("#F08A4B", "#FFD58A"), "#8E3A34", ("#FF9A4A", .12)),
    "petang": (("#7F84AE", "#94726A", "#646892"), ("#3B3468", "#E0785E"), "#3A2748", ("#FFB45E", .07)),
    "malam": (("#31405A", "#1F2A40", "#18213A"), ("#101938", "#33406F"), "#1B2344", ("#101730", .38)),
}


def lapis(o):
    malam = o["waktu"] == "malam"
    (dinding, lantai, lis), langit, atap, (tirai, kuat) = CAHAYA[o["waktu"]]

    def ruang(c):
        penuh(c, dinding)
        box(c, -600, 860, 3200, 1100, lantai)
        for i in range(-3, 14):
            line(c, [(i * 200, 872), (i * 200 + (i * 200 - 960) * 1.1, 1900)], "#000000", 3, .1)
        box(c, -600, 846, 3200, 20, lis)
        x, y, w, h = JENDELA
        box(c, x - 18, y - 18, w + 36, h + 36, "#8E5836", 8)
        c.save()
        c.rectangle(x, y, w, h)
        c.clip()
        grad(c, 0, y, 0, y + h, [(0, langit[0]), (1, langit[1])])
        c.paint()
        if malam:
            el(c, x + 240, y + 80, 34, 34, "#F3EBCB")
        poly(c, [(x - 10, y + h), (x - 10, y + 230), (x + 110, y + 180), (x + 230, y + 230), (x + 230, y + h)], atap)
        if o["waktu"] == "petang":
            for i in range(3):
                box(c, x + 40 + i * 62, y + 236, 26, 30, "#FFD98A", 3)
        c.restore()
        box(c, x + w / 2 - 6, y, 12, h, "#8E5836")
        # posters: code and a rocket
        box(c, 210, 190, 230, 310, "#1E2233", 6)
        for i in range(8):
            box(c, 234 + (i % 3) * 24, 220 + i * 30, 70 + (i * 37) % 80, 11, ("#6FE3FF", "#FFE08A", "#8FE39A")[i % 3], 5)
        text(c, "hello, world", 325, 484, 24, "#FFFFFF")
        box(c, 480, 230, 200, 250, "#E8743B", 6)
        poly(c, [(580, 262), (612, 330), (612, 400), (548, 400), (548, 330)], "#FFF3DB")
        el(c, 580, 338, 15, 15, "#3F7FBF")
        for q in (-1, 1):
            poly(c, [(580 + q * 32, 362), (580 + q * 60, 420), (580 + q * 32, 404)], "#D9432F")
        poly(c, [(562, 402), (598, 402), (580, 452)], "#F0B429")
        # calendar with the year
        if o["kalender"]:
            box(c, 1010, 240, 170, 200, "#FFF9EC", 6)
            box(c, 1010, 240, 170, 48, "#D9432F", 6)
            text(c, str(o["tahun"]), 1095, 366, 60, TINTA)
        # shelf
        box(c, 760, 330, 200, 14, "#8E5836", 4)
        for i, wrn in enumerate(("#D9534F", "#3F7FBF", "#F0B429", "#3FA66B")):
            box(c, 776 + i * 32, 250 + (i % 2) * 14, 26, 80 - (i % 2) * 14, wrn, 3)
        # mattress on the floor, left; wardrobe, right
        if o["kasur"]:
            box(c, -300, 790, 700, 100, "#F4EEDF", 26)
            box(c, -300, 800, 520, 92, "#5B7FB8", 26)
            box(c, 230, 750, 150, 70, "#FFFFFF", 28)
        box(c, 1730, 250, 400, 630, "#9A5E38", 10)
        box(c, 1926, 260, 6, 610, "#7A4B34")
        for q in (-22, 22):
            el(c, 1929 + q, 570, 8, 8, "#F0B429")
        if malam:
            c.rectangle(-600, -700, 3200, 2600)
            col(c, "#101730", .38)
            c.fill()
            glow(c, 960, 560, 700, "#FFD98A", .3)
        elif kuat:
            c.rectangle(-600, -700, 3200, 2600)
            col(c, tirai, kuat)
            c.fill()
        if o["waktu"] == "petang":  # the bulb is on
            line(c, [(960, -700), (960, -150)], "#3A2F38", 6)
            glow(c, 960, 60, 1150, "#FFD98A", .42)
            el(c, 960, -120, 40, 46, "#FFF1C4")
            box(c, 936, -186, 48, 40, "#5B5148", 8)
        elif o["waktu"] in ("pagi", "sore"):  # sun through the window, across the floor
            for a, b in ((x + 8, x + w / 2 - 14), (x + w / 2 + 14, x + w - 8)):
                poly(c, [(a, y), (b, y), (b - 620, 1240), (a - 720, 1240)], "#FFF1B8" if o["waktu"] == "pagi" else "#FFC070", .2)
                poly(c, [(a - 400, 880), (b - 330, 880), (b - 560, 1180), (a - 660, 1180)], "#FFF6D0" if o["waktu"] == "pagi" else "#FFD08A", .34)

    return [dict(gambar=ruang)]
