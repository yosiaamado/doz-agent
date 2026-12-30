from engine.gambar import *

OPSI = dict(waktu="malam", gembok="kunci", isi=True)


def gembok(c, x, y, k, buka):
    """Brass padlock. Origin: the top of its body."""
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.save()
    if buka:
        c.translate(30, 0)
        c.rotate(.5)
        c.translate(-30, -14)
    c.new_path()
    c.move_to(-30, 8)
    c.line_to(-30, -34)
    c.arc(0, -34, 30, pi, 2 * pi)
    c.line_to(30, 8)
    garis(c, "#8A93A5", 15)
    c.restore()
    box(c, -52, 2, 104, 88, "#000000", 16, .25)
    box(c, -52, -4, 104, 88, "#F0B429", 16)
    box(c, 22, -4, 30, 88, "#D99E25", 16)
    el(c, 0, 34, 13, 13, TINTA)
    poly(c, [(-7, 38), (7, 38), (11, 62), (-11, 62)], TINTA)
    c.restore()


def rantai(c, a, b, lendut=26):
    n = max(3, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 21))
    for i in range(n + 1):
        u = i / n
        x, y = lerp(a[0], b[0], u), lerp(a[1], b[1], u) + lendut * 4 * u * (1 - u)
        c.save()
        c.translate(x, y)
        c.rotate(math.atan2(b[1] - a[1], b[0] - a[0]) + lendut * 4 * (1 - 2 * u) / max(1, b[0] - a[0]))
        rr(c, -16, -9, 32, 18, 9) if i % 2 else rr(c, -14, -4, 28, 8, 4)
        garis(c, "#5E6979" if i % 2 else "#8A93A5", 7)
        c.restore()


def lapis(o):
    malam = o["waktu"] == "malam"

    def luar(c):
        penuh(c, "#7F8B9A")
        for i in range(-12, 48):  # corrugated wall
            box(c, i * 50, -700, 22, 1560, "#74808F")
        box(c, -600, -700, 3200, 380, "#5E6979")
        box(c, -600, -330, 3200, 24, "#48515F")
        box(c, 1010, -96, 160, 20, "#48515F", 6)  # the lamp over the door
        poly(c, [(1030, -76), (1150, -76), (1180, -30), (1000, -30)], "#E8743B")
        el(c, 1090, -28, 60, 11, "#FFF6CF" if malam else "#D8D2BE")
        box(c, -600, 868, 3200, 1100, "#8E8B88")
        box(c, -600, 860, 3200, 16, "#6B6A6C")
        for i in range(-3, 9):
            line(c, [(960 + (i - 3) * 260, 876), (960 + (i - 3) * 620, 1900)], "#827F7D", 4)
        # the door: ajar as far as its chain lets it, cartons to the top behind it
        x, w, h = 840, 500, 760
        box(c, x - 26, 868 - h - 26, w + 52, h + 26, "#3E4658", 8)
        box(c, x, 868 - h, w, h, "#23263A")
        if o["isi"]:
            c.save()
            c.rectangle(x, 868 - h, w, h)
            c.clip()
            for i in range(5):
                y = 868 - 74 - i * 153
                box(c, x + w - 190, y - 74, 206, 149, ("#D2A56C", "#C99A60")[i % 2], 6)
                box(c, x + w - 176, y - 36, 170, 58, "#FFF9EC", 7)
                text(c, "MASKER", x + w - 92, y + 8, 40, "#2F6FB5")
            box(c, x, 868 - h, w, h, "#141833", 0, .2)
            c.restore()
        d = w - 176  # the leaf
        poly(c, [(x, 868 - h), (x + d, 868 - h - 10), (x + d, 868 + 12), (x, 868)], "#6B7284")
        poly(c, [(x + 38, 868 - h + 42), (x + d - 38, 868 - h + 36), (x + d - 38, 440), (x + 38, 440)], "#7D8599")
        poly(c, [(x + 38, 520), (x + d - 38, 520), (x + d - 38, 832), (x + 38, 826)], "#7D8599")
        box(c, x + d - 14, 868 - h - 8, 14, h + 18, "#555C6E")
        if malam:
            box(c, -600, -700, 3200, 2600, "#0E1230", 0, .5)
            glow(c, 1090, 120, 760, "#FFE1A0", .42)
        if o["gembok"] != "tanpa":  # chain and lock stay bright
            box(c, x + d - 74, 462, 40, 36, "#F0B429", 8)
            box(c, x + w - 8, 462, 42, 36, "#5E6979", 8)
            rantai(c, (x + d - 54, 480), (x + w + 14, 480), 34)
            rantai(c, (x + d - 54, 494), (x + w + 14, 494), 62)
            gembok(c, x + d + 90, 566, 1.1, o["gembok"] == "buka")

    return [dict(gambar=luar)]
