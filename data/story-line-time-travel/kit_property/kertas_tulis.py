from engine.gambar import *

OPSI = dict(teks="CAK GPT\nSALAH.\nMAAF.", jari="", lebar=420, tinggi=380)


def gambar(c, t, o):
    """A sheet with a few words written by hand with a thick marker. Origin: its middle."""
    w, h = o["lebar"], o["tinggi"]
    box(c, -w / 2 + 7, -h / 2 + 10, w, h, "#000000", 6, .18)
    box(c, -w / 2, -h / 2, w, h, "#FFFDF6", 6)
    baris = str(o["teks"]).split("\n")
    lk = (h - 40) / len(baris)
    u = min(lk * .92, *((lk * .92) * (w - 50) / lebar_teks(c, s, lk * .92) for s in baris))
    for i, s in enumerate(baris):
        c.save()
        c.translate((-6, 8, -3)[i % 3], -h / 2 + 20 + lk * (i + .5) + u * .35)
        c.rotate((-.025, .02, -.015)[i % 3])
        text(c, s, 0, 0, u, "#24304F")
        c.restore()
    if o["jari"]:
        for q in (-1, 1):
            for i in range(4):
                line(c, [(q * (w / 2 + 20), 40 + i * 32), (q * (w / 2 - 30 - (i % 3 == 1) * 8), 36 + i * 32)], o["jari"], 30)
