from engine.gambar import *

OPSI = dict(waktu="malam")


def lapis(o):
    malam = o["waktu"] == "malam"
    dinding, gelap, lantai = ("#39415C", "#2F364E", "#262B3F") if malam else ("#DDE4EA", "#C6D0D9", "#A7B2BE")

    def luar(c):
        grad(c, 0, 0, 0, 700, [(0, "#121A3A"), (1, "#3A4678")] if malam else [(0, "#8FD3EC"), (1, "#E8F4EE")])
        penuh(c)
        r = random.Random(9)
        for i in range(30):
            x, h = -500 + i * 100, 160 + r.random() * 330
            box(c, x, 720 - h, 92, 900, ("#1C2547", "#222C54")[i % 2] if malam else ("#A9C3D1", "#BBD1DB")[i % 2])
            for a in range(3):
                for b in range(int(h / 40)):
                    if r.random() < .5:
                        box(c, x + 14 + a * 26, 736 - h + b * 40, 13, 19, "#F5C35B" if malam else "#EAF5F7")

    def ruang(c):
        c.push_group()
        penuh(c, dinding)
        c.set_operator(cr.OPERATOR_CLEAR)
        for i in range(-1, 5):
            c.rectangle(-140 + i * 480, 130, 440, 470)
            c.fill()
        c.set_operator(cr.OPERATOR_OVER)
        c.pop_group_to_source()
        c.paint()
        for i in range(-2, 6):
            box(c, i * 480 - 60, -200, 200, 46, "#F4F1DC" if not malam or i == 2 else "#59627F", 8)
        box(c, -600, 860, 3200, 1100, lantai)
        for i in range(-1, 5):  # cubicles
            x = i * 520 - 60
            box(c, x, 650, 490, 230, gelap, 10)
            box(c, x, 650, 490, 16, "#8A93A5", 8)
            box(c, x + 150, 560, 180, 112, "#1E2233", 8)
            box(c, x + 160, 570, 160, 90, "#6FA8D8" if i == 1 or not malam else "#2A3048", 4)
            box(c, x + 228, 668, 24, 16, "#1E2233")
            for j, w in enumerate(("#F0B429", "#E58A7B", "#8FE39A")):
                box(c, x + 24 + j * 38, 700 + j % 2 * 10, 30, 30, w, 2, .5 if malam else .9)
        if malam:
            glow(c, 960, 300, 760, "#FFF3C4", .16)

    return [dict(gambar=luar, paralaks=.4), dict(gambar=ruang)]
