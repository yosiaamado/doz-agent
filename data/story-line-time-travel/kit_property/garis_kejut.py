from engine.gambar import *

OPSI = dict(arah=0, jumlah=3, jarak=34, panjang=34, warna="#FFD84D", tebal=10)


def gambar(c, t, o):
    """Short strokes that fly off a small surprise. Origin: where it happens; `arah` in radians, 0 is to the right."""
    for i in range(int(o["jumlah"])):
        a = o["arah"] + (i - (o["jumlah"] - 1) / 2) * .5
        r0, r1 = o["jarak"], o["jarak"] + o["panjang"]
        for h, w in (("#3B2747", o["tebal"] + 7), (o["warna"], o["tebal"])):
            line(c, [(r0 * cos(a), r0 * sin(a)), (r1 * cos(a), r1 * sin(a))], h, w)
