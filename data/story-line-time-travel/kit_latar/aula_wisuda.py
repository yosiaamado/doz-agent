from engine.gambar import *

OPSI = dict(tahun="2015", spanduk="WISUDA SARJANA", spanduk_y=120, besar=False, cerah=False)
# curtain, its folds, stage, stage edge, carpet, its seams, strength of the lamps
_REDUP = ("#7E2B3A", "#6A2130", "#A9714A", "#8E5836", "#5A1C2A", "#4A1522", .3)
_CERAH = ("#F2B45C", "#E9A549", "#D9955C", "#B9743F", "#B9484B", "#A83E42", .55)


def lapis(o):
    tirai, lipat, panggung, tepi, karpet, sela, lampu = _CERAH if o["cerah"] else _REDUP

    def aula(c):
        penuh(c, tirai)
        for i in range(-6, 28):
            box(c, i * 100, -700, 46, 1600, lipat, 0, .7)
        box(c, -600, 620, 3200, 1300, panggung)
        box(c, -600, 620, 3200, 20, tepi)
        y, t = o["spanduk_y"], 60 if o["besar"] else 0
        box(c, 440, y, 1040, 190 + t, "#FFF3DB", 12)
        box(c, 454, y + 14, 1012, 162 + t, "#3F5E8C", 8)
        text(c, str(o["spanduk"]), 960, y + 92 - t * .15, 66, "#FFF9EC")
        text(c, str(o["tahun"]), 960, y + 156 + t * .9, 116 if t else 52, "#FFE08A")
        for x in (250, 1670):
            box(c, x - 40, 560, 80, 90, "#F4EEDF", 8)
            for i in range(11):
                a = pi + i * pi / 10
                el(c, x + 78 * cos(a), 540 + 80 * sin(a), 34, 34, ("#E58A7B", "#F0B429", "#57A96C")[i % 3])
        for x in (500, 960, 1420):
            glow(c, x, -40, 520, "#FFE9A8", lampu)

    def penonton(c):
        r = random.Random(2)
        for baris, y in enumerate((760, 850)):
            for i in range(-4, 22):
                x = i * 120 + baris * 60
                kulit = ("#A9714A", "#E3A877", "#C98A5B")[r.randrange(3)]
                box(c, x - 46, y + 28, 92, 300, "#2B2E42", 36)
                el(c, x, y, 35, 36, kulit)
                el(c, x, y - 2, 37, 35, TINTA)
                poly(c, [(x - 52, y - 28), (x, y - 48), (x + 52, y - 28), (x, y - 10)], "#33364C")
        box(c, -600, 960, 3200, 1000, karpet)
        for i in range(-6, 28):
            box(c, i * 130, 960, 6, 900, sela)

    return [dict(gambar=aula, paralaks=.8), dict(gambar=penonton, blur=3)]
