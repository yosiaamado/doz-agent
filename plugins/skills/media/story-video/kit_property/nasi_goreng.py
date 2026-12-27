from engine.gambar import *

OPSI = dict(habis=0)


def gambar(c, t, o):
    u = o["habis"]
    el(c, 0, 10, 140, 30, "#000000", .15)
    el(c, 0, 0, 136, 32, "#FFFFFF")
    el(c, 0, -3, 108, 22, "#E6E0D2")
    c.new_path()
    c.save()
    c.translate(0, -6)
    c.scale(88, 56 - 14 * u)
    c.arc(0, 0, 1, pi, 2 * pi)
    c.restore()
    c.close_path()
    col(c, "#D98A35")
    c.fill()
    r = random.Random(3)
    for i in range(30):
        a, q = r.random() * pi, r.random() * .86
        el(c, 88 * q * cos(a), -10 - (50 - 14 * u) * q * sin(a), 7, 5, ("#F0B35C", "#F6D27A", "#C5702A", "#3E8E57")[i % 4])
    el(c, -6, -50 + 14 * u, 40, 15, "#FFFFFF")
    el(c, -6, -54 + 14 * u, 16, 9, "#F6A821")
