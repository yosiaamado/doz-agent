from engine.gambar import *

OPSI = dict(lebar=1000, dalam=130, jumlah=90, sapu=0)


def gambar(c, t, o):
    """Confetti lying on the floor. Origin: the middle of the strip; `sapu` 0..1 leaves only the right part."""
    r = random.Random(11)
    for i in range(int(o["jumlah"])):
        x, y = (r.random() - .5) * o["lebar"], (r.random() - .5) * o["dalam"]
        w, a = ("#E8743B", "#3FA66B", "#F0B429", "#3F7FBF", "#D9432F", "#FFF9EC")[i % 6], r.random() * pi
        if x < -o["lebar"] / 2 + o["sapu"] * o["lebar"]:
            continue
        c.save()
        c.translate(x, y)
        c.scale(1, .45)
        c.rotate(a)
        box(c, -11, -7, 22, 14, w, 2)
        c.restore()
