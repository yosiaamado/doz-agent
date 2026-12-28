from engine.gambar import *

OPSI = dict(waktu="siang", tahun=2015, reklame="", warna="#3F7FBF", trotoar=80, ruko=0, basah=False)
_W = {"siang": (("#5FBBE0", "#FFE9B8"), "#9FC0CF", "#86AABB", "#E6F2F4", "#5D616D"),
      "sore": (("#E8743B", "#FFD98A"), "#A4688A", "#87527A", "#FFE08A", "#54485C"),
      "malam": (("#0F1636", "#3A3F78"), "#232C54", "#1B2344", "#F5C35B", "#2B2E42"),
      "hujan": (("#46546E", "#8C9AAE"), "#66758C", "#58667D", "#FFE08A", "#3E4556")}
_CAT = ("#E9B872", "#7FB7A4", "#D98C7A", "#8FB3CF", "#E3CF8E", "#C79BB0")
_TENDA = ("#C4515A", "#3F7FBF", "#2E8453", "#E08A2E")


def _ruko(c, no, waktu):
    """A row of small shops behind the pavement; `no` picks which corner of the city it is. No names on them."""
    r = random.Random(no * 7)
    x = -420 - r.randrange(200)
    while x < 2300:
        w, h = r.choice((300, 340, 380)), r.randrange(330, 440)
        cat, tenda = r.choice(_CAT), r.choice(_TENDA)
        box(c, x, 800 - h, w, h, cat)
        box(c, x - 6, 800 - h - 14, w + 12, 20, "#FFF3DB")
        box(c, x + w - 26, 800 - h, 26, h, "#000000", 0, .09)
        for i in range(3):  # upstairs windows
            box(c, x + 34 + i * (w - 60) / 3, 800 - h + 34, 52, 60, "#FFE9A8" if waktu in ("hujan", "malam") else "#CDEBEA", 4)
        box(c, x + 24, 640, w - 48, 160, "#4B4038" if r.random() < .5 else "#3F5E6C", 4)
        box(c, x + 36, 652, (w - 84) * .6, 104, "#FFD98A" if waktu in ("hujan", "malam") else "#BFDDE2", 4)
        n = int((w - 16) / 40)
        for i in range(n):
            q = (w - 16) / n
            poly(c, [(x + 8 + i * q, 596), (x + 8 + (i + 1) * q, 596), (x + 2 + (i + 1) * (q + .6), 650), (x + 2 + i * (q + .6), 650)],
                 tenda if i % 2 else "#FFF3DB")
        x += w + 8
    if waktu != "siang":
        box(c, -600, 300, 3200, 500, {"sore": "#8A3F2E", "malam": "#0F1636", "hujan": "#2A3852"}[waktu], 0,
            {"sore": .22, "malam": .55, "hujan": .42}[waktu])


def _pohon(c, x, waktu):
    d1, d2 = {"hujan": ("#3E6B5C", "#335A4E"), "malam": ("#24483F", "#1C3A33"), "sore": ("#7E9A4C", "#6A8440")}.get(waktu, ("#6FB56B", "#5AA05B"))
    box(c, x - 13, 560, 26, 262, "#7A4B34" if waktu != "hujan" else "#54382C", 8)
    for a, b, q, h in ((40, 470, 92, d2), (-46, 480, 88, d2), (0, 410, 104, d1), (-60, 430, 60, d1)):
        el(c, x + a, b, q, q * .86, h)
    box(c, x - 60, 806, 120, 22, "#8A7A70", 8)


def lapis(o):
    (atas, bawah), g1, g2, jendela, aspal = _W[o["waktu"]]
    baru = o["tahun"] >= 2020

    def langit(c):
        grad(c, 0, -100, 0, 800, [(0, atas), (1, bawah)])
        penuh(c)
        if o["waktu"] == "malam":
            el(c, 1500, 130, 48, 48, "#F3EBCB")
        elif o["waktu"] == "hujan":
            for x, y, k in ((120, 60, 2.3), (620, -40, 2.6), (1180, 50, 2.4), (1700, -30, 2.5)):
                awan(c, x, y, k, 5, warna="#5F6D86", a=1)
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
        tepi = 800 + o["trotoar"]
        if o["ruko"]:
            _ruko(c, o["ruko"], o["waktu"])
            for x in range(-380 + o["ruko"] * 90 % 400, 2300, 860):
                _pohon(c, x, o["waktu"])
        batu, nat = {"siang": ("#C9C2B4", "#B5AD9D"), "hujan": ("#747F91", "#667183")}.get(o["waktu"], ("#8B8392", "#7B7383"))
        box(c, -600, 800, 3200, o["trotoar"], batu)
        if o["trotoar"] > 100:
            for i in range(1, int(o["trotoar"] / 62)):
                box(c, -600, 800 + i * 62, 3200, 5, nat)
            for i in range(-6, 24):
                line(c, [(960 + (i * 130 - 960) * .82, 800), (i * 130, tepi)], nat, 5)
        for i in range(-10, 40):
            box(c, i * 80, tepi - 14, 40, 16, "#F0B429" if i % 2 else "#2B2B36")
        box(c, -600, tepi, 3200, 1100, aspal)
        for i in range(-3, 12):
            box(c, i * 260, tepi + 130 + (90 if o["trotoar"] > 100 else 0), 140, 14, "#FFF9EC", 4, .85)
        if o["basah"] or o["waktu"] == "hujan":
            for x, y, q in ((330, 1120, 150), (900, 1300, 210), (1420, 1150, 170), (1750, 1330, 160), (640, 1420, 130)):
                el(c, x, tepi + y - 1020, q, q * .19, "#9FC4DA" if o["waktu"] == "hujan" else "#FFD9A0", .42)
        for x in (140, 1780):  # street lamps
            box(c, x - 8, 360, 16, 450, "#3A3F4E", 6)
            line(c, [(x, 364), (x + 80, 340)], "#3A3F4E", 14)
            el(c, x + 92, 346, 30, 13, "#FFE9A8")
            if o["waktu"] in ("malam", "hujan"):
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
