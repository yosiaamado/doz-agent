from engine.gambar import *

OPSI = dict(nama="WARKOP BAROKAH", waktu="malam")
# sky from top to bottom, buildings, their windows (none by day), strength of the two lamps
CAHAYA = {
    "malam": (("#1B2350", "#5B4A7A"), "#262F5C", "#F5C35B", .45),
    "siang": (("#8FD3EC", "#E4F4EC"), "#A9C9DA", "#C6DEE9", 0),
    "sore": (("#F08A4B", "#FFD58A"), "#B0676A", "#FFD98A", .3),
}


def lapis(o):
    langit, gedung, jendela, lampu = CAHAYA[o["waktu"]]

    def luar(c):
        grad(c, 0, 0, 0, 800, [(0, langit[0]), (1, langit[1])])
        penuh(c)
        r = random.Random(1)
        for i in range(24):
            h = 120 + r.random() * 240
            box(c, -500 + i * 130, 700 - h, 118, 900, gedung)
            for b in range(int(h / 44)):
                if r.random() < .6:
                    box(c, -500 + i * 130 + 24 + 40 * (b % 2), 720 - h + b * 44, 16, 22, jendela, 2)
        for i in range(-1, 6):  # string lights hang in front of the skyline, above the roof
            for j in range(8):
                x, y = i * 480 + j * 60, -190 + 60 * sin(j * pi / 8)
                el(c, x, y, 10, 13, "#FFE08A")

    def warung(c):
        box(c, -600, 860, 3200, 1100, "#7A6A5E")
        box(c, 160, 220, 1600, 660, "#E9B87A")
        for i in range(17):
            box(c, 160 + i * 100, 220, 5, 660, "#C9955A")
        # shelf of jars and noodle packets
        for y in (430, 560):
            box(c, 260, y, 860, 16, "#8E5836", 4)
        for i in range(8):
            box(c, 280 + i * 104, 350, 70, 80, "#DCEBF0", 12)
            box(c, 286 + i * 104, 376, 58, 50, ("#C98F2B", "#D9534F", "#8E5836", "#F4EEDF")[i % 4], 8)
            box(c, 284 + i * 104, 338, 62, 16, "#D9432F", 5)
        for i in range(12):
            box(c, 276 + i * 70, 492, 56, 68, ("#F0B429", "#D9432F", "#3FA66B")[i % 3], 5)
            box(c, 284 + i * 70, 512, 40, 14, "#FFF9EC", 3)
        box(c, 1230, 330, 420, 290, "#2F4A3E", 8)
        for i, (a, b) in enumerate((("Kopi hitam", "3.000"), ("Es teh", "2.500"), ("Mi rebus", "7.000"))):
            text(c, a, 1256, 404 + i * 76, 40, "#FFF9EC", rata="l")
            text(c, b, 1580, 404 + i * 76, 36, "#FFE08A")
        for i in range(16):  # striped awning
            x = 100 + i * 107.5
            c.new_path()
            c.move_to(x + 20 - i * 2.5, 60)
            c.line_to(x + 127 - i * 2.5 - 2, 60)
            c.line_to(x + 107.5, 210)
            c.arc(x + 53.75, 210, 53.75, 0, pi)
            c.close_path()
            col(c, "#D9432F" if i % 2 else "#FFF3DB")
            c.fill()
        w = max(620, lebar_teks(c, str(o["nama"]), 58) + 80)
        box(c, 960 - w / 2, 34, w, 104, "#3FA6A0", 12)
        text(c, str(o["nama"]), 960, 107, 58, "#FFF9EC")
        for x in (420, 1500):
            line(c, [(x, 200), (x, 268)], "#3A3F4E", 5)
            el(c, x, 284, 20, 24, "#FFF6CF")
            if lampu:
                glow(c, x, 284, 420, "#FFD98A", lampu)
        # the counter customers sit at
        box(c, 220, 700, 1480, 44, "#8E5836", 10)
        box(c, 250, 744, 1420, 136, "#A9714A")

    return [dict(gambar=luar, paralaks=.5), dict(gambar=warung)]
