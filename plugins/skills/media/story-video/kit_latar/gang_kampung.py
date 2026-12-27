from engine.gambar import *

OPSI = {}


def langit(c):
    grad(c, 0, 0, 0, 900, [(0, "#5FBBE0"), (.7, "#CDEBEA"), (1, "#FFE9B8")])
    penuh(c)
    el(c, 1500, 170, 70, 70, "#FFF6CF")
    for x, y, k in ((250, 190, 1.3), (980, 120, 1), (1750, 330, 1.2), (700, -120, 1.4), (1300, -230, 1.1)):
        awan(c, x, y, k, 4)


def _tanaman(c, x):
    for i in range(9):
        a = -pi + i * pi / 8
        c.new_path()
        c.move_to(x, 870)
        c.curve_to(x + 60 * cos(a), 800 + 20 * sin(a), x + 120 * cos(a), 780 + 100 * sin(a), x + 150 * cos(a), 830 + 70 * sin(a))
        c.curve_to(x + 90 * cos(a), 830 + 60 * sin(a), x + 30 * cos(a), 850, x + 16, 870)
        col(c, "#3E8E57" if i % 2 else "#57A96C")
        c.fill()
    poly(c, [(x - 44, 850), (x + 44, 850), (x + 32, 920), (x - 32, 920)], "#B9593A")


def rumah(c):
    r = random.Random(8)
    for x, w, tembok, atap, h in ((-260, 560, "#F2D6A2", "#C5553A", 430), (330, 480, "#A8D0C0", "#A8452F", 380),
                                  (840, 420, "#F3E3C6", "#C5553A", 330), (1280, 520, "#E9B08A", "#A8452F", 400),
                                  (1800, 500, "#CFE0B0", "#C5553A", 440)):
        y = 880 - h
        box(c, x, y, w, h, tembok)
        poly(c, [(x - 50, y + 14), (x + 80, y - 130), (x + w - 80, y - 130), (x + w + 50, y + 14)], atap)
        for i in range(5):
            line(c, [(x - 30 + i * 22, y - 10 - i * 26), (x + w + 30 - i * 22, y - 10 - i * 26)], "#8E3A28", 4, .5)
        box(c, x + 60, y + 110, 120, 130, "#6B4A3A", 6)
        box(c, x + 70, y + 120, 100, 110, "#8FC7D8")
        box(c, x + 116, y + 120, 8, 110, "#6B4A3A")
        box(c, x + w - 190, y + 90, 120, h - 90, "#8E5836", 6)
        el(c, x + w - 90, y + h / 2 + 60, 8, 8, "#F0B429")
    box(c, -600, 870, 3200, 1100, "#C9A878")
    box(c, -600, 870, 3200, 22, "#A98658")
    for _ in range(60):
        el(c, -300 + r.random() * 2600, 920 + r.random() * 260, 10 + r.random() * 22, 5, "#B08D5E", .6)
    for _ in range(40):  # ground that only 9:16 shows
        el(c, -300 + r.random() * 2600, 1190 + r.random() * 320, 14 + r.random() * 26, 6, "#B08D5E", .6)
    for x in (300, 1290):
        _tanaman(c, x)


def lapis(o):
    return [dict(gambar=langit, paralaks=.35), dict(gambar=rumah, paralaks=.8, blur=5)]
