from engine.gambar import *

OPSI = dict(jumlah=70, lebar=1900, tinggi=1500)


def gambar(c, t, o):
    r = random.Random(11)
    for i in range(int(o["jumlah"])):
        x, laju, fase = (r.random() - .5) * o["lebar"], 300 + r.random() * 260, r.random() * 6
        y = -r.random() * o["tinggi"] * .5 + t * laju
        if y > o["tinggi"]:
            y %= o["tinggi"]
        c.save()
        c.translate(x + 34 * sin(t * 2 + fase), y)
        c.rotate(t * 3 + fase)
        c.scale(1, .35 + .65 * abs(cos(t * 5 + fase)))
        box(c, -11, -7, 22, 14, ("#E8743B", "#3FA66B", "#F0B429", "#3F7FBF", "#D9432F")[i % 5], 3)
        c.restore()
