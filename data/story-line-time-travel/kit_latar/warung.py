from engine.gambar import *

OPSI = dict(nama="WARUNG SEMBAKO")


def lapis(o):
    def ruang(c):
        penuh(c, "#8CC7A1")
        for i in range(-6, 26):
            box(c, i * 110, -700, 5, 1580, "#79B48F")
        box(c, -600, 880, 3200, 1200, "#C9A27A")
        for y in (960, 1070, 1210, 1390):
            line(c, [(-600, y), (2600, y)], "#B58D64", 4)
        for i in range(-4, 16):
            line(c, [(960 + (i * 200 - 960) * .8, 880), (i * 200, 1700)], "#B58D64", 4)
        box(c, -600, 864, 3200, 18, "#6E9F80")
        # sign over the shop
        w = lebar_teks(c, str(o["nama"]), 62) + 60
        box(c, 712 - w / 2, 4, w, 98, "#C4515A", 14)
        text(c, str(o["nama"]), 712, 75, 62, "#FFF3DB")
        # strips of sachets hang from a rail
        box(c, 300, 132, 1330, 12, "#7A4B34", 6)
        for i in range(12):
            x, h = 330 + i * 110, ("#D9432F", "#F0B429", "#7A4B34", "#3F7FBF", "#E58A7B")[i % 5]
            for j in range((4, 3, 5, 3)[i % 4]):
                box(c, x, 144 + j * 48, 64, 44, h, 5)
                box(c, x + 10, 156 + j * 48, 44, 12, "#FFF9EC", 3)
        # shelves
        for y in (470, 600, 730):
            box(c, 300, y, 1330, 16, "#7A4B34", 4)
        for i in range(15):
            box(c, 316 + i * 86, 398, 66, 72, ("#F0B429", "#D9432F", "#3FA66B", "#F0B429")[i % 4], 6)
            box(c, 326 + i * 86, 418, 46, 18, "#FFF9EC", 4)
        for i in range(16):
            k = ("#8FC7D8", "#C79BB0", "#E9B872")[i % 3]
            box(c, 316 + i * 82, 526, 50, 74, k, 10)
            box(c, 326 + i * 82, 514, 30, 16, "#FFF9EC", 4)
        for i in range(11):
            box(c, 312 + i * 120, 660, 100, 70, ("#E9D3A0", "#D98C7A")[i % 2], 8)
            box(c, 330 + i * 120, 680, 64, 22, "#FFF9EC", 4)
        # rice sacks and eggs on the floor, left
        for x, h in ((170, "#F4EEDF"), (300, "#EADFC6")):
            box(c, x, 750, 150, 160, h, 34)
            box(c, x + 34, 800, 82, 44, "#3FA66B", 8)
            text(c, "BERAS", x + 75, 832, 24, "#FFF9EC")

    def meja(c):
        """The counter she stands behind. Its top edge is y 800."""
        for i in range(3):  # sweets in jars, right end
            x = 1420 + i * 104
            box(c, x, 690, 88, 112, "#DCEBF0", 16)
            for a in range(9):
                el(c, x + 18 + a % 3 * 26, 786 - a // 3 * 24, 11, 11, ("#D9432F", "#F0B429", "#3FA66B")[(a + i) % 3])
            box(c, x - 4, 676, 96, 22, "#D9432F", 8)
        el(c, 1360, 1152, 520, 24, "#000000", .13)
        box(c, 930, 800, 860, 38, "#8E5836", 10)
        box(c, 950, 838, 820, 312, "#B9774A")
        for x in (950, 1223, 1496):
            box(c, x + 18, 862, 237, 262, "#A9683E", 8)
        box(c, 950, 838, 820, 12, "#000000", 0, .12)

    return [dict(gambar=ruang), dict(gambar=meja)]
