from engine.gambar import *

OPSI = dict(tahun=["2025", "2023", "2021", "2019", "2017", "2015"])


def lapis(o):
    def dasar(c):
        penuh(c, "#120F2E")
        for i in range(11):
            k = 1 - i / 11
            el(c, 960, 540, 1700 * k ** 1.7, 1400 * k ** 1.7, ("#1D1748", "#2A2064")[i % 2])
        glow(c, 960, 540, 620, "#6FE3FF", .75)

    def garis_cahaya(c):
        r = random.Random(5)
        for i in range(64):
            a, d = r.random() * 2 * pi, 230 + r.random() * 800
            p = 60 + d * .28
            line(c, [(960 + d * cos(a), 540 + d * sin(a)), (960 + (d + p) * cos(a), 540 + (d + p) * sin(a))],
                 ("#6FE3FF", "#8A5BFF", "#FFFFFF")[i % 3], 2 + d / 170, .65)

    def angka(c):
        n = len(o["tahun"])
        for i, s in enumerate(o["tahun"]):  # biggest and nearest first, shrinking towards the light
            v = i / max(1, n - 1)
            a, d = -2.5 + i * 1.25, lerp(700, 250, v)
            c.save()
            c.translate(960 + d * cos(a), 540 + d * .62 * sin(a))
            c.rotate(.25 * sin(i * 2))
            text(c, str(s), 0, 0, lerp(135, 50, v), "#FFE08A", a=lerp(.9, .6, v))
            c.restore()

    return [dict(gambar=dasar, paralaks=.4), dict(gambar=garis_cahaya, paralaks=1.6), dict(gambar=angka, paralaks=1.2)]
