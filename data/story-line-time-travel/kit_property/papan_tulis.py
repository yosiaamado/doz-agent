from engine.gambar import *

OPSI = dict(teks="", jadi=1, lebar=760, tinggi=430, kaki=True, ukuran=44)


def gambar(c, t, o):
    w, h = o["lebar"], o["tinggi"]
    if o["kaki"]:
        for q in (-1, 1):
            line(c, [(q * w * .38, h / 2), (q * w * .42, h / 2 + 260)], "#8A93A5", 16)
    box(c, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, "#8A93A5", 14)
    box(c, -w / 2, -h / 2, w, h, "#FBFCFF", 6)
    box(c, -w / 2 + 30, h / 2 + 6, w - 60, 16, "#6B7284", 6)
    for i, x in enumerate(("#D9432F", "#3F7FBF", "#2E8453")):
        box(c, -w / 2 + 60 + i * 66, h / 2 - 4, 52, 12, x, 6)
    if o["teks"]:
        baris, sisa = str(o["teks"]).split("\n"), int(o["jadi"] * len(str(o["teks"])) + .5)
        for i, s in enumerate(baris):
            if sisa > 0:
                text(c, s[:sisa], -w / 2 + 46, -h / 2 + 40 + (i + .6) * o["ukuran"] * 1.35, o["ukuran"],
                     "#D9432F" if i == 0 and len(baris) > 1 else "#2B3450", rata="l")
            sisa -= len(s) + 1
    o["_isi"](c)
