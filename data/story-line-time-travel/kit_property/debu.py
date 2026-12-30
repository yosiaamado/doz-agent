from engine.gambar import *

OPSI = dict(lebar=300, tinggi=600)


def gambar(c, t, o):
    """Dust and a cobweb over something nobody touches. Origin: the middle; size `lebar` x `tinggi`."""
    w, h = o["lebar"], o["tinggi"]
    box(c, -w / 2, -h / 2, w, h, "#B9AE9F", w * .16, .42)
    r = random.Random(4)
    for i in range(34):
        el(c, -w * .44 + r.random() * w * .88, -h * .46 + r.random() * h * .92, 7, 5, "#EFE7D8", .7)
    x, y = -w / 2, -h / 2
    for a in (.05, .5, .95, 1.4):
        line(c, [(x, y), (x + w * .62 * cos(a), y + w * .62 * sin(a))], "#FFFFFF", 4, .9)
    for q in (.22, .4, .57):
        for a, b in ((.05, .5), (.5, .95), (.95, 1.4)):
            m = (a + b) / 2
            c.new_path()
            c.move_to(x + w * q * cos(a), y + w * q * sin(a))
            c.curve_to(x + w * q * .86 * cos(m), y + w * q * .86 * sin(m), x + w * q * .86 * cos(m), y + w * q * .86 * sin(m), x + w * q * cos(b), y + w * q * sin(b))
            garis(c, "#FFFFFF", 4, .9)
