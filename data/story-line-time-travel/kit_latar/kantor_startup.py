from engine.gambar import *

OPSI = dict(nama="", warna="#E8743B", waktu="siang", lampu=1)
LANGIT = {"siang": ("#8FD3EC", "#FFF0CF"), "senja": ("#5B5C9E", "#F2A56B"), "malam": ("#101938", "#3A3F78")}


def lapis(o):
    def luar(c):
        jam = o["waktu"]
        grad(c, 0, 0, 0, 800, [(0, LANGIT[jam][0]), (1, LANGIT[jam][1])])
        penuh(c)
        for i in range(26):
            h = 180 + (i * 97) % 260
            box(c, -500 + i * 118, 760 - h, 104, 900, {"siang": ("#A9C9D6", "#BFD8E0"), "senja": ("#6A5F8E", "#7D6E9A"), "malam": ("#232C54", "#1B2344")}[jam][i % 2])
            if jam != "siang":  # lit windows
                for k in range(12):
                    if (i * 7 + k * 5) % (3 if jam == "malam" else 5) == 0:
                        box(c, -486 + i * 118 + k % 3 * 28, 786 - h + k // 3 * 44, 18, 24, "#F5C35B", 2, .85)
        if jam == "malam":
            for i in range(26):
                el(c, -400 + (i * 173) % 2700, -80 + (i * 89) % 420, 3, 3, "#FFF9EC", .7)
            return
        for x, y in ((300, 150), (1100, 90), (1700, 200)):
            awan(c, x, y, 1.2, 4, warna="#FFFFFF" if jam == "siang" else "#F6C9A8", a=.9 if jam == "siang" else .5)

    def ruang(c):
        for i in range(-2, 7):  # window frames
            box(c, i * 380 - 10, -700, 20, 1500, "#FFF9EC")
        box(c, -600, 60, 3200, 18, "#FFF9EC")
        box(c, -600, -700, 3200, 600, "#F4EEDF")
        box(c, -600, 760, 3200, 120, "#FFF3DB")
        box(c, -600, 870, 3200, 1100, "#C99A6A")
        for i in range(12):
            box(c, -600, 930 + i * 84, 3200, 4, "#A97C50", 0, .5)
        if o["nama"]:
            box(c, 610, 170, 700, 230, o["warna"], 24)
            text(c, str(o["nama"]), 960, 320, min(120, 120 * 620 / max(1, lebar_teks(c, str(o["nama"]), 120))), "#FFF9EC")
        for x, w in ((330, "#F0B429"), (960, "#3FA6A0"), (1590, "#F0B429")):
            line(c, [(x, -700), (x, 20)], "#3A3F4E", 5)
            c.new_path()
            c.arc(x, 62, 62, pi, 2 * pi)
            c.close_path()
            col(c, w)
            c.fill()
            el(c, x, 64, 24, 12, "#FFF6CF")
        for x in (110, 1810):  # plants
            for i in range(9):
                a = pi + i * pi / 8
                line(c, [(x, 700), (x + 70 * cos(a), 610 + 90 * sin(a)), (x + 120 * cos(a), 640 + 130 * sin(a))], ("#3E8E57", "#57A96C")[i % 2], 26)
            poly(c, [(x - 62, 700), (x + 62, 700), (x + 46, 872), (x - 46, 872)], "#FFFFFF")
        for x, w in ((390, "#D9534F"), (1530, "#5B7FB8")):  # bean bags
            c.new_path()
            c.move_to(x - 140, 890)
            c.curve_to(x - 150, 740, x - 60, 690, x, 690)
            c.curve_to(x + 80, 700, x + 150, 780, x + 140, 890)
            c.close_path()
            col(c, w)
            c.fill()
        if o["waktu"] != "siang":  # the room itself stays lit
            box(c, -600, -700, 3200, 2600, "#141833", 0, .1 if o["waktu"] == "senja" else .2)
        if o["lampu"] < 1:
            box(c, -600, -700, 3200, 2600, "#141833", 0, .5 * (1 - o["lampu"]))

    return [dict(gambar=luar, paralaks=.4), dict(gambar=ruang)]
