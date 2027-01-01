from engine.gambar import *

OPSI = dict(teks="LAKI-LAKI", pudar=0, jari="", kulit="")


def _bayi(c, a):
    """A curled-up baby in profile, sucking its thumb. Soft shapes, nothing medical."""
    for warna, g, k in (("#8FB0C9", 7, .5), ("#DCEAF2", 0, 1)):
        el(c, -62, -18, 62 + g, 58 + g, warna, a * k)  # head
        el(c, -118, -6, 11 + g, 10 + g, warna, a * k)  # nose
        el(c, 42, 34, 88 + g, 62 + g, warna, a * k)  # back and tummy
        line(c, [(88, 62), (34, 96), (-20, 92)], warna, 36 + 2 * g, a * k)  # leg
        line(c, [(-20, 92), (-34, 74)], warna, 24 + 2 * g, a * k)
        line(c, [(8, 30), (-44, 62), (-88, 34)], warna, 24 + 2 * g, a * k)  # arm to the mouth
    c.new_path()
    c.arc(-86, -18, 10, .3, pi - .3)
    garis(c, "#4E6C85", 5, a)
    c.new_path()
    c.arc(-102, 16, 8, .2, pi * .8)
    garis(c, "#4E6C85", 4, a)
    line(c, [(-18, 24), (-6, 42), (14, 48)], "#A9C3D6", 5, a)


def gambar(c, t, o):
    """Printed scan: a fan of light with a curled-up baby, a white strip with a word under it. Origin: its middle; 440 x 520."""
    box(c, -214, -252, 440, 520, "#000000", 14, .2)
    box(c, -220, -260, 440, 520, "#FFFDF6", 14)
    box(c, -198, -238, 396, 376, "#101A2B", 6)
    c.save()
    rr(c, -198, -238, 396, 376, 6)
    c.clip()
    c.new_path()
    c.move_to(-38, -226)
    c.line_to(38, -226)
    c.line_to(186, 62)
    c.curve_to(110, 142, -110, 142, -186, 62)
    c.close_path()
    col(c, "#2C4661")
    c.fill_preserve()
    c.clip()
    r = random.Random(3)
    for _ in range(150):
        el(c, r.uniform(-190, 190), r.uniform(-230, 130), r.uniform(4, 13), r.uniform(2, 4), "#86A7C0", r.uniform(.08, .26))
    el(c, 2, 0, 166, 112, "#16263B", .85)
    _bayi(c, 1 - cl(o["pudar"]))
    c.restore()
    if str(o["teks"]):
        s = str(o["teks"])
        text(c, s, 0, 222, min(70, 70 * 350 / lebar_teks(c, s, 76)), "#2F6FB0", a=1 - cl(o["pudar"]))
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * 244, 60 + i * 40), (q * (192 - (i % 3 == 1) * 10), 54 + i * 40)], o["jari"], 38)
