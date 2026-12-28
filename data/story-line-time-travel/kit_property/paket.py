from engine.gambar import *

OPSI = dict(jumlah=1, lebar=640, atas=False, warna="#C99B63", pusat=0, renggang=1)
_W, _H = 148, 104


def _kemasan(c, i, warna="#C99B63"):
    """One parcel in brown paper: tape, address label, the shop's bag. Origin: its centre."""
    w, h = _W - (i * 37 % 4) * 9, _H - (i * 23 % 3) * 10
    dasar = (warna, "#B98A52", "#D6AC78")[i % 3]
    box(c, -w / 2 + 5, -h / 2 + 8, w, h, "#000000", 9, .18)
    box(c, -w / 2, -h / 2, w, h, dasar, 9)
    box(c, w / 2 - 20, -h / 2, 20, h, "#000000", 9, .1)
    box(c, -w / 2, -9, w, 18, "#EFD9B0", 0, .85)
    box(c, -w / 2 + 12, -h / 2 + 12, 62, 40, "#FFF9EC", 4)
    for j in range(3):
        box(c, -w / 2 + 18, -h / 2 + 19 + j * 10, 46 - j * 9, 4, "#8A93A5", 2)
    x, y = w / 2 - 38, h / 2 - 22
    poly(c, [(x - 11, y - 8), (x + 11, y - 8), (x + 13, y + 11), (x - 13, y + 11)], "#3FA6A0")
    c.new_path()
    c.arc(x, y - 8, 6, pi, 2 * pi)
    garis(c, "#3FA6A0", 3)


def _tumpuk(lebar):
    """Places in a heap, bottom row first: wide below, narrower above."""
    n, y, hasil = max(2, int(lebar // (_W - 6))), 0, []
    while len(hasil) < 80:
        for i in range(n):
            j = len(hasil)
            hasil.append(((i - (n - 1) / 2) * (_W - 4) + 9 * sin(j * 2.7), y - _H / 2 + 3 * sin(j * 1.9), .06 * sin(j * 3.3)))
        y -= _H - 12
        n = max(2, n - (len(hasil) % 3 > 0))
    return hasil


def gambar(c, t, o):
    if o["atas"]:  # from above: parcels all over the floor, `pusat` keeps a hole of that radius free
        r = random.Random(5)
        i = 0
        for b in range(23):
            for k in range(13):
                x = ((k - 6) * 142 + (b % 2) * 66 + r.uniform(-16, 16)) * o["renggang"]
                y = ((b - 11) * 112 + r.uniform(-14, 14)) * o["renggang"]
                a = r.uniform(-.5, .5)
                i += 1
                if math.hypot(x, y) < o["pusat"] or (1 < o["jumlah"] < i):
                    continue
                c.save()
                c.translate(x, y)
                c.rotate(a)
                _kemasan(c, i, o["warna"])
                c.restore()
        return
    n = o["jumlah"]
    if n == 1:
        return _kemasan(c, 0, o["warna"])
    tempat = _tumpuk(o["lebar"])
    for i in range(min(len(tempat), math.ceil(n))):
        x, y, a = tempat[i]
        u = cl(n - i)
        c.save()
        c.translate(x, y - 160 * (1 - u) ** 2)
        c.rotate(a + .3 * (1 - u))
        _kemasan(c, i, o["warna"])
        c.restore()
