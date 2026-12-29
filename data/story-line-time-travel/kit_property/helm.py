from engine.gambar import *

OPSI = dict(tulisan="", warna="#FFF3DB", gelap="#D9C49C", strip="", warna_tulisan="#2F6FB5", cat=False, kosong=True)


def _tulis(c, s, warna, cat):
    """The word on the forehead. `cat`: hand-painted, letters shrink because the space ran out."""
    c.save()
    if c.get_matrix().xx < 0:  # stays readable when the wearer faces left
        c.scale(-1, 1)
    if cat:
        n = len(s)
        uk = [lerp(66, 33, i / max(1, n - 1)) for i in range(n)]
        w = [lebar_teks(c, h, u) + 1 for h, u in zip(s, uk)]
        k = min(1, 178 / sum(w))
        x = -sum(w) * k / 2
        for i, (h, u, b) in enumerate(zip(s, uk, w)):
            c.save()
            c.translate(x + b * k / 2, -73 + (3, -3, 2, -2)[i % 4])
            c.rotate((-.1, .07, -.05, .09)[i % 4])
            c.scale(k, k)
            text(c, h, 0, 0, u, warna)
            c.restore()
            x += b * k
        line(c, [(-58, -72), (-58, -61)], warna, 5)  # a run of paint
    else:
        uk = min(50, 50 * 162 / lebar_teks(c, s, 50))
        text(c, s, 0, -72, uk, warna)
    c.restore()


def cangkang(c, warna, gelap, tulisan="", warna_tulisan="#FFFFFF", strip="", cat=False, belakang=False):
    """The shell in head coordinates (head centre at the origin, radius 94): characters wear the same drawing."""
    if belakang:
        el(c, 0, -14, 110, 112, warna)
        box(c, -104, 16, 208, 18, strip or gelap)
        return
    c.new_path()
    c.move_to(-106, 34)
    c.curve_to(-126, -98, -62, -142, 0, -140)
    c.curve_to(62, -142, 126, -98, 106, 34)
    c.curve_to(104, 44, 86, 44, 84, 32)
    c.curve_to(90, -26, 62, -52, 0, -52)
    c.curve_to(-62, -52, -90, -26, -84, 32)
    c.curve_to(-86, 44, -104, 44, -106, 34)
    c.close_path()
    col(c, warna)
    c.fill_preserve()
    c.save()
    c.clip()
    el(c, 128, -20, 48, 130, gelap, .75)
    if strip:
        box(c, -130, -8, 260, 14, strip)
    el(c, -46, -122, 26, 9, "#FFFFFF", .4)
    c.restore()
    c.new_path()
    c.move_to(-92, -26)
    c.curve_to(-70, -66, 70, -66, 92, -26)
    garis(c, gelap, 13)
    if tulisan:
        _tulis(c, str(tulisan), warna_tulisan, cat)


def gambar(c, t, o):
    if not o["kosong"]:  # on a head: only the shell, the face stays visible
        return cangkang(c, o["warna"], o["gelap"], o["tulisan"], o["warna_tulisan"], o["strip"], o["cat"])
    c.new_path()  # the lining, seen through the opening
    c.move_to(-96, 20)
    c.curve_to(-92, -70, 92, -70, 96, 20)
    c.curve_to(70, 62, -70, 62, -96, 20)
    col(c, "#3A3F52")
    c.fill()
    el(c, 0, 30, 66, 16, "#23273A")
    line(c, [(-90, 34), (-44, 82), (0, 88)], "#23273A", 9)
    line(c, [(90, 34), (52, 76), (8, 90)], "#23273A", 9)
    box(c, -10, 79, 26, 18, "#D9432F", 5)
    cangkang(c, o["warna"], o["gelap"], o["tulisan"], o["warna_tulisan"], o["strip"], o["cat"])
