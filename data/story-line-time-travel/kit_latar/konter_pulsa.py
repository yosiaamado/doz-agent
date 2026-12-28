from engine.gambar import *

OPSI = dict(nama="KONTER PULSA")


def lapis(o):
    def luar(c):
        grad(c, 0, -400, 0, 860, [(0, "#F08A4B"), (1, "#FFDCA0")])
        penuh(c)
        r = random.Random(4)
        for i in range(11):
            h = 220 + r.random() * 260
            box(c, -560 + i * 140, 860 - h, 130, h, ("#C97A62", "#BB6B5C")[i % 2], 4)
            for b in range(int(h / 52)):
                for a in range(3):
                    if r.random() < .55:
                        box(c, -542 + i * 140 + a * 36, 884 - h + b * 52, 18, 26, "#FFE08A", 2, .8)
        el(c, 300, 250, 74, 74, "#FFF1C4")
        box(c, -600, 860, 3200, 1200, "#B79E8C")
        for y in (950, 1060, 1200, 1380):
            line(c, [(-600, y), (2600, y)], "#A38A78", 4)
        for i in range(-4, 16):
            line(c, [(960 + (i * 180 - 960) * .8, 860), (i * 180, 1700)], "#A38A78", 4)
        # the kiosk
        box(c, 850, 60, 960, 830, "#4B5F8F")
        box(c, 880, 130, 900, 750, "#C6D3EE")
        for i in range(9):
            box(c, 880 + i * 100, 130, 4, 750, "#B3C2E2")
        # posters and phone cards; prices are made up
        box(c, 906, 262, 166, 176, "#FFD84D", 8)
        text(c, "PULSA", 989, 314, 44, "#D9432F")
        for i, s in enumerate(("5.000", "10.000")):
            text(c, s, 989, 364 + i * 48, 38, "#2B3450")
        box(c, 1330, 262, 150, 176, "#3FA66B", 8)
        text(c, "KARTU", 1405, 308, 36, "#FFF9EC")
        box(c, 1366, 328, 78, 92, "#FFF9EC", 8)
        box(c, 1382, 354, 46, 40, "#F0B429", 6)
        for y in (560, 720):
            box(c, 900, y, 870, 14, "#4B5F8F", 4)
        for i in range(11):  # phone cases on hooks
            x, k = 912 + i * 80, ("#E58A7B", "#57A96C", "#F0B429", "#7D5A9B", "#8FC7D8")[i % 5]
            box(c, x, 452, 54, 100, k, 12)
            el(c, x + 15, 470, 6, 6, "#2B3450")
            box(c, x, 612, 54, 100, ("#F0B429", "#7D5A9B", "#E58A7B")[i % 3], 12)
            el(c, x + 15, 630, 6, 6, "#2B3450")
        for i in range(10):  # striped awning
            x = 830 + i * 100
            c.new_path()
            c.move_to(x + 10, 50)
            c.line_to(x + 110, 50)
            c.line_to(x + 100, 122)
            c.arc(x + 50, 122, 50, 0, pi)
            c.close_path()
            col(c, "#3F7FBF" if i % 2 else "#FFF3DB")
            c.fill()
        w = lebar_teks(c, str(o["nama"]), 62) + 60
        box(c, 1130 - w / 2, -34, w, 92, "#D9432F", 14)
        text(c, str(o["nama"]), 1130, 34, 62, "#FFF9EC")

    def etalase(c):
        """Glass counter with phones. Its top edge is y 800."""
        el(c, 1390, 1152, 440, 22, "#000000", .16)
        box(c, 1000, 838, 790, 312, "#3E4F78", 6)
        box(c, 1018, 850, 754, 210, "#DDF0F4", 4)
        box(c, 1018, 950, 754, 8, "#9FB3C8")
        for i in range(8):
            for y in (862, 964):
                box(c, 1236 + i * 68, y, 46, 80, "#ECECF0" if (i + y) % 2 else "#2B3450", 8)
                box(c, 1241 + i * 68, y + 10, 36, 56, ("#4FA8D8", "#E8743B", "#57A96C")[(i + y // 100) % 3], 3)
        poly(c, [(1060, 850), (1110, 850), (1050, 1060), (1018, 1060), (1018, 990)], "#FFFFFF", .4)
        box(c, 980, 800, 830, 38, "#5C74A8", 10)
        box(c, 1000, 1060, 790, 90, "#33436A", 6)

    return [dict(gambar=luar), dict(gambar=etalase)]
