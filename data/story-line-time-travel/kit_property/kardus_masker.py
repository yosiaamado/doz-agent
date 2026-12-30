from engine.gambar import *

OPSI = dict(susun=None, jumlah=1, nota=False, jari="", kuat=1)
_W, _H = 210, 156


def satu(c, i=0, nota=False):
    """One sealed carton with MASKER on it. Origin: its centre."""
    w, h = _W, _H
    dasar = ("#D2A56C", "#C99A60", "#DAB07A")[(i * 7) % 3]
    box(c, -w / 2, -h / 2, w, h, dasar, 6)
    box(c, w / 2 - 22, -h / 2, 22, h, "#000000", 6, .1)
    box(c, -w / 2, h / 2 - 12, w, 12, "#000000", 6, .12)
    box(c, -20, -h / 2, 40, h, "#EBD3A6", 0, .8)
    box(c, -88, -36, 176, 58, "#FFF9EC", 7)
    text(c, "MASKER", 0, 8, 43, "#2F6FB5")
    if nota:  # the order note, taped on: small here, large it is the property `nota`
        c.save()
        c.translate(58, 48)
        c.rotate(.06)
        box(c, -30, -26, 60, 48, "#FFFFFF", 3)
        box(c, -30, -26, 60, 11, "#3FA6A0", 3)
        for j in range(2):
            box(c, -23, -8 + j * 11, 46 - j * 14, 5, "#8A93A5", 2)
        box(c, -14, -33, 28, 11, "#F5E6A8", 0, .9)
        c.restore()


def gambar(c, t, o):
    if not o["susun"]:
        satu(c, 0, o["nota"])
        if o["jari"]:
            for q in (-1, 1):
                for i in range(4):
                    line(c, [(q * 106, -10 + i * 20), (q * 82, -8 + i * 20)], o["jari"], 21)
        return
    kol = list(o["susun"])  # height of each column, in cartons; the foot is on y 0
    n, urut = len(kol), []
    for b in range(max(kol)):
        urut += [(k, b) for k in range(n) if b < kol[k]]
    batas = cl(o["jumlah"]) * len(urut)
    for i, (k, b) in enumerate(urut):
        u = cl(batas - i)
        if u <= 0:
            break
        x = (k - (n - 1) / 2) * (_W + 2) + 5 * sin(k * 3.1 + b * 1.7)
        y = -_H / 2 - b * (_H + 2) - 130 * (1 - u) ** 2
        c.save()
        c.translate(x, y)
        satu(c, i, (k * 3 + b * 5) % 7 == 0)
        if o["kuat"] < 1:
            box(c, -_W / 2, -_H / 2, _W, _H, "#141833", 6, 1 - o["kuat"])
        c.restore()
