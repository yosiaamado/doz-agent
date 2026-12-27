from engine.gambar import *

OPSI = dict(waktu="siang", tahun=2015, reklame="", warna="#3F7FBF")
_W = {"siang": (("#5FBBE0", "#FFE9B8"), "#9FC0CF", "#86AABB", "#E6F2F4", "#5D616D"),
      "sore": (("#E8743B", "#FFD98A"), "#A4688A", "#87527A", "#FFE08A", "#54485C"),
      "malam": (("#0F1636", "#3A3F78"), "#232C54", "#1B2344", "#F5C35B", "#2B2E42")}


def lapis(o):
    (atas, bawah), g1, g2, jendela, aspal = _W[o["waktu"]]
    baru = o["tahun"] >= 2020

    def langit(c):
        grad(c, 0, -100, 0, 800, [(0, atas), (1, bawah)])
        penuh(c)
        if o["waktu"] == "malam":
            el(c, 1500, 130, 48, 48, "#F3EBCB")
        else:
            el(c, 1500, 260 if o["waktu"] == "sore" else 150, 70, 70, "#FFF6CF")
            for x, y in ((260, 160), (900, 60), (1750, 300)):
                awan(c, x, y, 1.2, 4, a=.8)

    def gedung(c):
        r = random.Random(6)
        for i in range(22):
            x, w, h = -500 + i * 140, 128, 260 + r.random() * (460 if baru else 250)
            box(c, x, 800 - h, w, 1000, (g1, g2)[i % 2], 4)
            for a in range(4):
                for b in range(int(h / 46)):
                    if r.random() < .6:
                        box(c, x + 14 + a * 27, 820 - h + b * 46, 15, 24, jendela, 2, .8)
        if baru:  # elevated rail
            for i in range(-1, 6):
                box(c, i * 430 + 60, 520, 40, 400, "#B9BDC8")
            box(c, -600, 490, 3200, 40, "#D5D8E0")
            box(c, 180, 410, 760, 80, "#D9432F", 26)
            for i in range(9):
                box(c, 212 + i * 78, 428, 56, 32, "#CDEBEA", 6)

    def jalan(c):
        box(c, -600, 800, 3200, 80, "#C9C2B4" if o["waktu"] == "siang" else "#8B8392")
        for i in range(-10, 40):
            box(c, i * 80, 866, 40, 16, "#F0B429" if i % 2 else "#2B2B36")
        box(c, -600, 880, 3200, 1100, aspal)
        for i in range(-3, 12):
            box(c, i * 260, 1010, 140, 14, "#FFF9EC", 4, .85)
        for x in (140, 1780):  # street lamps
            box(c, x - 8, 360, 16, 450, "#3A3F4E", 6)
            line(c, [(x, 364), (x + 80, 340)], "#3A3F4E", 14)
            el(c, x + 92, 346, 30, 13, "#FFE9A8")
            if o["waktu"] == "malam":
                glow(c, x + 92, 350, 330, "#FFE9A8", .5)
        if o["reklame"]:
            for x in (1160, 1500):
                box(c, x, 480, 24, 330, "#5B6275")
            box(c, 1060, 250, 560, 260, "#3A3F4E", 10)
            box(c, 1076, 266, 528, 228, o["warna"], 4)
            baris = str(o["reklame"]).split("\n")
            uk = min(76, *(76 * 480 / max(1, lebar_teks(c, s, 76)) for s in baris), 200 / len(baris) / 1.15)
            for i, s in enumerate(baris):
                text(c, s, 1340, 380 + uk * .35 + (i - (len(baris) - 1) / 2) * uk * 1.15, uk, "#FFFFFF")

    return [dict(gambar=langit, paralaks=.3), dict(gambar=gedung, paralaks=.65), dict(gambar=jalan)]
