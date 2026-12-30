from engine.gambar import *

OPSI = dict(nama="NALA\nLAHIR", tanggal="19 AGU 2019", bunyi=0, tombol="", padam=0)


def _lonceng(c, x, y, k, warna):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.new_path()
    c.move_to(-19, 12)
    c.curve_to(-13, 4, -15, -22, 0, -22)
    c.curve_to(15, -22, 13, 4, 19, 12)
    c.close_path()
    col(c, warna)
    c.fill()
    el(c, 0, -23, 4, 4, warna)
    el(c, 0, 16, 6, 5, warna)
    c.restore()


def gambar(c, t, o):
    """Phone with the alarm on it. Same size and origin as `ponsel`: 116 x 216, its centre."""
    b, q = o["bunyi"], o["_t"]
    c.translate(3.2 * b * sin(q * 60), 0)
    c.rotate(.035 * b * sin(q * 47))
    if b > 0:
        for i in range(3):
            u = (q * 1.3 + i / 3) % 1
            for s in (-1, 1):
                c.new_path()
                m = 0 if s > 0 else pi
                c.arc(s * 46, 0, 40 + 60 * u, m - .5, m + .5)
                garis(c, "#FFD84D", 6, b * (1 - u))
    box(c, -58, -108, 116, 216, "#23233A", 24)
    c.save()
    rr(c, -52, -102, 104, 204, 18)
    c.clip()
    nyala = b * (.5 + .5 * sin(q * 14))
    box(c, -52, -102, 104, 204, "#33407A")
    box(c, -52, -102, 104, 204, "#C4515A", 0, .55 * nyala)
    el(c, 0, -60, 60 + 6 * nyala, 60 + 6 * nyala, "#FFFFFF", .08)
    c.save()
    c.translate(0, -62)
    c.rotate(.3 * b * sin(q * 30))
    _lonceng(c, 0, 0, 1, "#FFD84D")
    c.restore()
    for i, s in enumerate(str(o["nama"]).split("\n")):
        text(c, s, 0, -4 + i * 31, min(33, 33 * 94 / lebar_teks(c, s, 33)), "#FFFFFF")
    box(c, -47, 38, 94, 22, "#FFF9EC", 9)
    text(c, str(o["tanggal"]), 0, 54, min(15, 15 * 86 / lebar_teks(c, str(o["tanggal"]), 15)), "#24304F")
    if o["tombol"]:
        box(c, -40, 68, 80, 25, "#D9432F", 11)
        text(c, str(o["tombol"]), 0, 86, 15, "#FFF9EC")
    else:  # the switch: it is on
        box(c, -19, 69, 38, 20, "#57A96C", 10)
        el(c, 9, 79, 8, 8, "#FFFFFF")
    if o["padam"] > 0:
        box(c, -52, -102, 104, 204, "#0D0C14", 0, o["padam"])
    c.restore()
    box(c, -16, -96, 32, 9, "#15151F", 4)
