from engine.gambar import *

OPSI = dict(arah="petak", waktu="siang", rusak=1, bekas=False)

HIJAU, HIJAU2, UJUNG = "#5FA845", "#4C9139", "#B9CF5A"
MATI, MATI2, MATI3 = "#A97B3F", "#8C6231", "#C79B5B"
TANAH, TANAH2 = "#B98B5E", "#9C7249"


def rumpun(c, x, y, s, mati=0, i=0):
    """One clump of rice. Healthy: upright; dead: brown, most of it lying flat to one side."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if mati:
        a = (MATI, MATI3, MATI2)[i % 3]
        rebah = (1.25, .95, 1.4, .35)[i % 4]
        for k in range(4):
            r = rebah + (k - 1.5) * .16
            L = 62 + (i * 7 + k * 11) % 26
            line(c, [(k * 5 - 8, 0), (k * 5 - 8 + L * .5 * sin(r), -L * .6 * cos(r) - 4), (k * 5 - 8 + L * sin(r), -L * cos(r) * .8)], a, 7)
    else:
        for k in range(5):
            r = (k - 2) * .24 + .05 * ((i + k) % 3 - 1)
            L = 78 + (i * 5 + k * 13) % 18
            line(c, [(k * 5 - 10, 0), (k * 5 - 10 + L * sin(r), -L * cos(r))], (HIJAU, HIJAU2)[(i + k) % 2], 8)
            if k % 2 == 0:
                line(c, [(k * 5 - 10 + L * .86 * sin(r), -L * .86 * cos(r)), (k * 5 - 10 + L * 1.1 * sin(r) + 7, -L * cos(r) + 2)], UJUNG, 7)
    c.restore()


def petak(c, kiri, kanan, y0, y1, mati, benih):
    """A plot between two slanted edges; `kiri(y)` and `kanan(y)` give x."""
    dasar = "#8B6B45" if mati else "#6FB04E"
    poly(c, [(kiri(y0), y0), (kanan(y0), y0), (kanan(y1), y1), (kiri(y1), y1)], dasar)
    y, b = y0 + 12, 0
    r = random.Random(benih)
    while y <= y1:
        s = lerp(.3, 1.0, (y - y0) / (y1 - y0))
        x, i = kiri(y) + 26 * s, 0
        while x < kanan(y) - 12 * s:
            if not (mati and r.random() < .12):  # bare earth between the dead clumps
                rumpun(c, x + r.uniform(-6, 6) * s, y, s, mati, b * 3 + i + int(r.random() * 3))
            x += (40 if mati else 34) * s
            i += 1
        y += 34 * s
        b += 1


def lapis(o):
    sore = o["waktu"] == "sore"

    def langit(c):
        w = [(0, "#F2A65A"), (.7, "#FFE3B0"), (1, "#FFF0D0")] if sore else [(0, "#5FBBE0"), (1, "#EAF6EE")]
        grad(c, 0, -250, 0, 560, w)
        penuh(c)
        if sore:
            glow(c, 1290, 330, 320, "#FFF3C4", .8)
            el(c, 1290, 330, 58, 58, "#FFF6CF")
        else:
            for x, y in ((560, 60), (1180, -60), (1650, 130), (250, -80)):
                awan(c, x, y, 1.2, 4)

    def bukit(c):
        a, b = ("#B98F86", "#A67C6C") if sore else ("#9CC7C2", "#7FB59F")
        for x, w, h in ((420, 520, 210), (1080, 620, 260), (1700, 560, 200), (-120, 480, 190)):
            c.new_path()
            c.move_to(x - w, 560)
            c.curve_to(x - w * .4, 560 - h * .3, x - w * .3, 560 - h, x, 560 - h)
            c.curve_to(x + w * .3, 560 - h, x + w * .4, 560 - h * .3, x + w, 560)
            col(c, a)
            c.fill()
        for i in range(26):  # far trees
            x = -560 + i * 128 + (i * 53) % 60
            el(c, x, 545, 74, 34 + (i * 17) % 22, b)
        for x, k in ((340, 1), (1530, -1), (1610, 1)):  # coconut palms
            line(c, [(x, 560), (x + 10 * k, 380)], "#8A6A4C", 11)
            for r in (-1.3, -.7, -.1, .5, 1.2):
                c.new_path()
                c.move_to(x + 10 * k, 380)
                c.curve_to(x + 10 * k + 50 * sin(r), 380 - 50 * cos(r), x + 10 * k + 80 * sin(r), 380 - 34 * cos(r), x + 10 * k + 92 * sin(r), 380 + 22 - 20 * cos(r))
                garis(c, "#4E9444", 13)

    def tanah(c):
        box(c, -700, 552, 3400, 1500, "#6FB04E")
        for i in range(5):  # far plots, all green
            box(c, -700, 566 + i * 15, 3400, 8, (HIJAU, "#86C15E")[i % 2])
        ke = lambda x: (lambda y: 960 + (x - 960) * lerp(.52, 1, (y - 640) / 350))
        if o["arah"] == "petak":
            petak(c, ke(-900), ke(520), 640, 990, 0, 3)
            petak(c, ke(1400), ke(2820), 640, 990, 0, 5)
            petak(c, ke(566), ke(1354), 640, 990, 1 if o["rusak"] else 0, 7)
            for x in (543, 1377):  # the bunds between the plots
                f = ke(x)
                poly(c, [(f(640) - 8, 632), (f(640) + 8, 632), (f(990) + 22, 996), (f(990) - 22, 996)], TANAH)
        else:  # looking the other way: the village road, everything green
            petak(c, ke(-900), ke(2820), 640, 870, 0, 9)
            box(c, -700, 866, 3400, 150, "#CDA877")
            box(c, -700, 866, 3400, 10, "#B08A5C")
            for i in range(40):
                el(c, -640 + (i * 197) % 3300, 890 + (i * 37) % 110, 13, 5, "#B08A5C", .6)
            if o["bekas"]:  # where the car stood: two tracks and dry earth
                for y in (896, 946):
                    for i in range(17):
                        box(c, 715 + i * 30, y, 22, 24, "#7E5730", 4)
        box(c, -700, 984, 3400, 270, TANAH)
        box(c, -700, 984, 3400, 12, "#CDA277")
        r = random.Random(4)
        for i in range(70):
            x, y = r.uniform(-680, 2680), r.uniform(1010, 1235)
            el(c, x, y, r.uniform(7, 16), 5, TANAH2, .6)
        for i in range(60):  # grass along both edges
            x = -690 + i * 57
            for k in (-1, 0, 1):
                line(c, [(x + k * 5, 996), (x + k * 13, 972 - (i * 7) % 12)], HIJAU2, 6)
        box(c, -700, 1250, 3400, 900, "#6FB04E")
        for b in range(9):
            for i in range(38):
                rumpun(c, -640 + i * 92 + (b % 2) * 46, 1330 + b * 74, 1.15, 0, b * 5 + i)
        if sore:
            box(c, -700, -800, 3400, 2900, "#F2964A", 0, .14)

    return [dict(gambar=langit, paralaks=.3), dict(gambar=bukit, paralaks=.6), dict(gambar=tanah)]
