from engine.gambar import *

OPSI = dict(warna="#57A96C", gelap="#458C58", terang="#8CC56B")


def gambar(c, t, o):
    """Leaves close behind a face: she is standing among plants, or so it seems. Origin: the middle; 340 x 340."""
    box(c, -200, -200, 400, 400, o["gelap"])
    r = random.Random(4)
    for i in range(26):
        x, y, a = r.uniform(-170, 170), r.uniform(-170, 170), r.uniform(-1.2, 1.2) + .05 * sin(o["_t"] * 1.3 + i)
        c.save()
        c.translate(x, y)
        c.rotate(a)
        el(c, 0, 0, 38, 17, (o["warna"], o["terang"], o["warna"])[i % 3])
        line(c, [(-30, 0), (30, 0)], o["gelap"], 3)
        c.restore()
