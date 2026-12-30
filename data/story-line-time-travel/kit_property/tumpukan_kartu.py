from engine.gambar import *

OPSI = dict(jumlah=30, lebar=230, tebal=17, teks="", tinggi_teks=0, goyang=0)
_W = ("#FFF9EC", "#F6E7C4", "#FFF3DB", "#E9F0F4")


def gambar(c, t, o):
    """A pile of cards seen from the side. Origin: the middle of its foot. The newest one is still falling."""
    n, w, h = o["jumlah"], o["lebar"], o["tebal"]
    if n <= 0:
        return
    el(c, 0, 2, w * .6, 13, "#000000", .16)
    for i in range(int(math.ceil(n))):
        a = cl(n - i)
        r = random.Random(i * 31)
        x = r.uniform(-12, 12) + o["goyang"] * i * .5 * sin(o["_t"] * 3)
        y = -(i + 1) * h - 150 * (1 - a) ** 2
        c.save()
        c.translate(x, y)
        c.rotate(r.uniform(-.02, .02))
        box(c, -w / 2, 0, w, h + 1, "#C9B99A", 4)
        box(c, -w / 2, 0, w, h - 4, _W[i % 4], 4)
        box(c, -w / 2 + 8, 3, 46, h - 10, ("#D9432F", "#7D5A9B", "#2E8453")[i % 3], 3)
        c.restore()
    if o["teks"]:
        s = str(o["teks"]).split("\n")
        uk = min(58, *(58 * (w + 90) / lebar_teks(c, q, 58) for q in s))
        H = 40 + len(s) * uk * 1.1
        y = -(o["tinggi_teks"] or min(n * h * .5, 420)) - H / 2
        box(c, -w / 2 - 74, y + 6, w + 148, H, "#000000", 18, .2)
        box(c, -w / 2 - 74, y, w + 148, H, "#FFF9EC", 18)
        box(c, -w / 2 - 67, y + 7, w + 134, H - 14, "#D9432F", 13)
        for i, q in enumerate(s):
            text(c, q, 0, y + 20 + uk * .86 + i * uk * 1.1, uk, "#FFF9EC")
