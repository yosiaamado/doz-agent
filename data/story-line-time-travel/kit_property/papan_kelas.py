from engine.gambar import *

OPSI = dict(teks="", hapus=0, jadi=1, lebar=640, tinggi=330, ukuran=60)


def gambar(c, t, o):
    """The whiteboard on the wall of `smk`. `jadi` 0 to 1 writes `teks`, `hapus` 0 to 1 wipes it off from the right. Origin: its centre."""
    w, h, s = o["lebar"], o["tinggi"], str(o["teks"])
    box(c, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, "#8A93A5", 10)
    box(c, -w / 2, -h / 2, w, h, "#FBFCFF", 4)
    box(c, -w / 2 + 40, h / 2 + 8, w - 80, 14, "#6B7284", 5)
    x = w / 2 - w * o["hapus"]
    c.save()
    c.rectangle(-w / 2, -h / 2, max(0, x + w / 2), h)
    c.clip()
    baris, sisa = s.split("\n"), int(o["jadi"] * len(s) + .5)
    for i, b in enumerate(baris):
        if sisa > 0:
            text(c, b[:sisa], -w / 2 + 44, -h / 2 + 34 + (i + .7) * o["ukuran"] * 1.35, o["ukuran"], "#D9432F" if i == 0 and len(baris) > 1 else "#2B3450", rata="l")
        sisa -= len(b) + 1
    c.restore()
    if 0 < o["hapus"]:
        for i in range(5):
            box(c, x + 20, -h / 2 + 40 + i * 54, max(0, w / 2 - x - 40), 16, "#C9D2E2", 8, .35)
