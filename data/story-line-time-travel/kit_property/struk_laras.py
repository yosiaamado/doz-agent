from engine.gambar import *

OPSI = dict(nama=1, gambar=1, kusut=0, bola=False, jari="", lengan="", tutup="", lipat=0, balik=False)
BIRU = "#3F5E8C"


def _tangan_tulis(c, s, x, y, uk, u):
    """Handwritten capitals: strokes with a slight wobble, `u` 0 to 1 writes them. Real pen lines, no font."""
    H = {"S": [[(.85, .12), (.5, 0), (.15, .15), (.2, .42), (.75, .56), (.85, .82), (.5, 1), (.12, .86)]],
         "A": [[(0, 1), (.48, 0), (.95, 1)], [(.2, .64), (.78, .62)]],
         "N": [[(.08, 1), (.1, .02), (.86, .98), (.9, 0)]],
         "G": [[(.88, .16), (.5, 0), (.1, .3), (.12, .76), (.5, 1), (.9, .8), (.9, .54), (.56, .55)]],
         "U": [[(.08, 0), (.1, .72), (.48, 1), (.86, .74), (.9, 0)]]}
    lebar = uk * .78
    x -= lebar * len(s) / 2
    for i, h in enumerate(s):
        v = cl(u * len(s) - i)
        if v <= 0:
            break
        dy, m = (7, -6, 4, -8, 5)[i % 5] * uk / 120, (.03, -.04, .02, .05, -.03)[i % 5]
        garisnya = H[h]
        for j, g in enumerate(garisnya):
            w = cl(v * len(garisnya) - j)
            n = max(2, round(w * len(g))) if w > 0 else 0
            if n:
                line(c, [(x + i * lebar + a * uk * .6 + (b - .5) * m * uk, y + dy + b * uk) for a, b in g[:n]], BIRU, uk * .105)


def _isi(c, o):
    # the printed part of the receipt
    text(c, "ISI PULSA", 0, -318, 34, "#A08E6C")
    text(c, "10.000", 0, -278, 34, "#A08E6C")
    for i in range(13):
        line(c, [(-150 + i * 25, -254), (-139 + i * 25, -254)], "#C9B78F", 4)
    if o["nama"] > 0:
        _tangan_tulis(c, "SANGU", 4, -214, 84, o["nama"])
        if o["nama"] >= 1:
            line(c, [(-140, -104), (-20, -110), (146, -102)], BIRU, 7)
    if o["gambar"] > 0:
        a = cl(o["gambar"] * 3)
        rr(c, -152, -42, 100, 176, 16)  # phone
        garis(c, BIRU, 9, a)
        line(c, [(-116, 108), (-88, 108)], BIRU, 8, a)
        for i in range(3):  # squares of a code to scan
            for j in range(3):
                if (i + j * 2) % 4 != 1:
                    box(c, -132 + i * 22, -14 + j * 24, 15, 16, BIRU, 2, a)
        a = cl(o["gambar"] * 3 - 1)
        line(c, [(-34, 48), (0, 38), (36, 46)], BIRU, 10, a)  # arrow
        line(c, [(14, 20), (38, 46), (12, 68)], BIRU, 10, a)
        a = cl(o["gambar"] * 3 - 2)
        for d in (0, 14):  # money
            c.save()
            c.translate(108 - d * .6, 46 - d)
            c.rotate(.05)
            rr(c, -48, -32, 96, 64, 5)
            col(c, "#F3E7C6", a)
            c.fill_preserve()
            garis(c, BIRU, 8, a)
            c.restore()
        el(c, 101, 32, 15, 15, BIRU, a)


def _bola(c):
    p = [(-62, 8), (-50, -34), (-16, -58), (24, -54), (56, -26), (62, 14), (40, 48), (0, 60), (-42, 44)]
    poly(c, [(x + 5, y + 9) for x, y in p], "#000000", .16)
    poly(c, p, "#F3E7C6")
    for a in (((-50, -34), (-10, -12), (24, -54)), ((-10, -12), (-42, 44)), ((-10, -12), (30, 12), (62, 14)), ((30, 12), (0, 60))):
        line(c, a, "#CDB98C", 4)
    line(c, [(-34, 4), (-22, 22)], BIRU, 5)
    line(c, [(8, -30), (24, -20)], BIRU, 5)


def gambar(c, t, o):
    """The top part, with the name, can still be folded away (`lipat`): it is squeezed towards the fold at y -66."""
    u = 0 if o["bola"] else o["lipat"]
    if u <= 0:
        return _kertas(c, o)
    for atas in (True, False):
        c.save()
        if atas:
            c.translate(0, -66)
            c.scale(1, lerp(1, .13, u))
            c.translate(0, 66)
        c.rectangle(-700, -700 if atas else -66, 1400, 634 if atas else 1800)
        c.clip()
        _kertas(c, dict(o, jari="", balik=u > .5) if atas else o)
        if atas:
            box(c, -208, -380, 416, 316, "#8E7440", 0, .3 * u)
        c.restore()
    line(c, [(-200, -66), (200, -66)], "#BFA976", 5, u)


def _kertas(c, o):
    """A phone-counter receipt with Laras's pen drawing on it: SANGU, phone, arrow, money. 400 x 760."""
    if o["bola"]:
        return _bola(c)
    k = o["kusut"]
    kiri = [(-200 + (9 * sin(i * 2.3)) * k, -380 + i * 76) for i in range(11)]
    kanan = [(200 + (9 * sin(i * 1.7 + 1)) * k, -380 + i * 76) for i in range(11)]
    bawah = [(200 - i * 25, 380 + (14 if i % 2 else 0)) for i in range(17)]
    p = kiri[:1] + kanan + bawah + kiri[::-1]
    poly(c, [(x + 8, y + 12) for x, y in p], "#000000", .18)
    poly(c, p, "#F3E7C6")
    if k:
        c.save()
        c.new_path()
        for q in p:
            c.line_to(*q)
        c.close_path()
        c.clip()
        for a, w in (([(-210, -260), (-60, -200), (-210, -60)], "#E3D3A8"), ([(210, -390), (60, -300), (210, -150)], "#E9DBB5"),
                     ([(-40, 390), (60, 200), (210, 260), (210, 400)], "#E3D3A8"), ([(-210, 90), (-90, 160), (-210, 330)], "#EADCB8")):
            poly(c, a, w, k)
    if not o["balik"]:
        _isi(c, o)
    if k:
        for a in (((-200, -210), (-70, -168), (40, -236), (200, -180)), ((-70, -168), (-96, 30), (-200, 96)), ((40, -236), (72, -380)),
                  ((-96, 30), (30, 150), (200, 92)), ((30, 150), (-20, 380)), ((-96, 30), (60, -20), (200, -40))):
            line(c, a, "#BFA976", 4, .6 * k)
            line(c, [(x + 4, y + 5) for x, y in a], "#FFFDF0", 4, .7 * k)
        c.restore()
    if o["tutup"]:  # a finger lies across the name
        w = o["tutup"]
        line(c, [(330, -60), (560, 60)], o["lengan"] or w, 190)
        line(c, [(230, -120), (330, -70)], w, 150)
        for i, (x, y) in enumerate(((-146, -222), (-172, -168), (-156, -114))):
            line(c, [(210, -190 + i * 52), (x, y)], "#000000", 66, .16)
            line(c, [(210, -194 + i * 52), (x, y - 4)], w, 60)
            el(c, x - 6, y - 6, 17, 20, "#EDBE92")
    if o["jari"]:  # both hands at the lower edges, arms from below
        for s in (-1, 1):
            if o["lengan"]:
                line(c, [(s * 262, 300), (s * 330, 560)], o["jari"], 96)
                line(c, [(s * 312, 500), (s * 420, 980)], o["lengan"], 158)
            el(c, s * 246, 250, 74, 82, o["jari"])
            for i in range(4):
                line(c, [(s * 238, 180 + i * 44), (s * (168 - (i % 3 == 1) * 12), 172 + i * 44)], o["jari"], 38)
                line(c, [(s * 214, 201 + i * 44), (s * 176, 195 + i * 44)], "#000000", 3, .16)
