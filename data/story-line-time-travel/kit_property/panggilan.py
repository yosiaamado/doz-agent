from engine.gambar import *

OPSI = dict(nama="", warna="#57A96C", latar="#F3EAD9", jari=150)


def gambar(c, t, o):
    r = o["jari"]
    u = o["_t"] % 1.4 / 1.4
    el(c, 0, 0, r + 14 + 34 * u, r + 14 + 34 * u, o["warna"], .35 * (1 - u))
    el(c, 0, 0, r + 14, r + 14, "#FFFFFF")
    el(c, 0, 0, r + 6, r + 6, o["warna"])
    el(c, 0, 0, r, r, o["latar"])
    c.save()
    c.new_path()
    c.arc(0, 0, r, 0, 2 * pi)
    c.clip()
    o["_isi"](c)
    c.restore()
    if o["nama"]:
        w = lebar_teks(c, str(o["nama"]), 40) + 56
        box(c, -w / 2, r - 14, w, 62, "#FFFFFF", 31)
        text(c, str(o["nama"]), 0, r + 31, 40, TINTA)
