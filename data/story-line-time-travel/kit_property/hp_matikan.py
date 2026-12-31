from engine.gambar import *

OPSI = dict(tekan=0, mati=0, teks="MATIKAN\nCAK GPT", pesan=0, nama="WULAN", isi_pesan="SETUJU, PAK.\nMATIIN DULU.")


def gambar(c, t, o):
    """The owner's switch of Cak GPT on a phone: his face in `isi`, one big red button. Origin: the middle; 600 x 1100."""
    m, k = cl(o["mati"]), cl(o["tekan"])
    box(c, -306, -546, 636, 1116, "#000000", 72, .25)
    box(c, -318, -558, 636, 1116, "#1E212B", 72)
    c.save()
    rr(c, -290, -530, 580, 1060, 50)
    c.clip()
    box(c, -290, -530, 580, 1060, "#BFE3D3")
    c.save()
    c.rectangle(-290, -530, 580, 620)
    c.clip()
    box(c, -290, -530, 580, 620, "#2F6F7A")
    glow(c, 0, -160, 340, "#FFE08A", .5 * (1 - m))
    o["_isi"](c)
    box(c, -290, -530, 580, 620, "#0E1424", 0, .72 * m)
    c.restore()
    box(c, -290, 90, 580, 460, "#FFF9EC")
    d = 14 * k
    box(c, -240, 160, 480, 268, "#7E1F1A", 48)
    box(c, -240, 142 + d, 480, 268, "#7C8496" if m > .5 else "#D9432F", 48)
    baris = str(o["teks"]).split("\n")
    for i, s in enumerate(baris):
        text(c, s, 0, 262 + d + i * 86, min(82, 82 * 430 / lebar_teks(c, s, 82)), "#FFFFFF")
    if o["pesan"] > .02:  # an answer slides in from the top
        c.save()
        c.translate(0, -330 * (1 - ease(o["pesan"], 0, 1)))
        box(c, -272, -470, 544, 300, "#FFFDF6", 36)
        el(c, -206, -404, 42, 42, "#F0A23A")
        text(c, str(o["nama"])[0], -206, -385, 54, "#FFFFFF")
        text(c, str(o["nama"]), -146, -385, 54, "#24304F", rata="l")
        for i, s in enumerate(str(o["isi_pesan"]).split("\n")):
            text(c, s, 0, -288 + i * 80, min(74, 74 * 490 / lebar_teks(c, s, 74)), "#24304F")
        c.restore()
    c.restore()
    box(c, -70, -512, 140, 26, "#1E212B", 13)
