from engine.gambar import *

OPSI = dict(nama="MAS BAYU", teks="1 PESAN", jam="12.00", warna="#57A96C", kulit="#D99A68", jari=True, latar="#3B2F63")


def gambar(c, t, o):
    """A phone that has just received one message: sender and text in large letters. Origin: its middle; 600 x 1100."""
    box(c, -306, -546, 636, 1116, "#000000", 72, .25)
    box(c, -318, -558, 636, 1116, "#1E212B", 72)
    c.save()
    rr(c, -290, -530, 580, 1060, 50)
    c.clip()
    box(c, -290, -530, 580, 1060, o["latar"])
    glow(c, 0, -300, 460, "#8A7BD0", .5)
    text(c, str(o["jam"]), 0, -300, 150, "#FFFFFF")
    baris = str(o["teks"]).split("\n")
    h = 150 + 82 * len(baris)
    box(c, -266, -180, 532, h, "#FFFDF6", 40)
    el(c, -200, -108, 46, 46, o["warna"])
    text(c, str(o["nama"])[0], -200, -88, 58, "#FFFFFF")
    text(c, str(o["nama"]), -136, -90, min(56, 56 * 376 / lebar_teks(c, str(o["nama"]), 56)), "#24304F", rata="l")
    for i, s in enumerate(baris):
        text(c, s, 0, 22 + i * 82, min(76, 76 * 480 / lebar_teks(c, s, 76)), "#D9432F" if len(baris) == 1 else "#24304F")
    c.restore()
    box(c, -70, -512, 140, 26, "#1E212B", 13)
    if o["jari"]:
        for i in range(4):
            line(c, [(-352, 60 + i * 84), (-292 + (i % 2) * 10, 50 + i * 84)], o["kulit"], 66)
