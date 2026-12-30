from engine.gambar import *

OPSI = dict(nama="AKUN TANPA NAMA", teks="TAHUN DEPAN\nADA WABAH.\nMASKER BAKAL HABIS.", ketik=1, komentar=["KEBANYAKAN NONTON FILM", "JUALAN MASKER, YA?", "HAHAHA"], maju=0)
_WARNA = ("#F0B429", "#57A96C", "#D9534F", "#8E6BB8")


def _orang(c, x, y, r, warna, tanda=""):
    el(c, x, y, r, r, warna)
    if tanda:
        text(c, tanda, x, y + r * .42, r * 1.25, "#FFFFFF")
        return
    c.save()
    c.new_path()
    c.arc(x, y, r, 0, 2 * pi)
    c.clip()
    el(c, x, y + r * .95, r * .72, r * .6, "#FFFFFF", .85)
    c.restore()
    el(c, x, y - r * .18, r * .36, r * .38, "#FFFFFF", .85)


def gambar(c, t, o):
    """A post on the internet with its comments. 920 wide; origin: the middle of the post's top edge."""
    box(c, -454, 8, 920, 430, "#000000", 34, .2)
    box(c, -460, 0, 920, 430, "#FFFFFF", 34)
    _orang(c, -390, 66, 40, "#8A93A5", "?")
    text(c, str(o["nama"]), -330, 82, 44, "#6E6E7A", rata="l")
    sisa = int(cl(o["ketik"]) * len(str(o["teks"])))
    for i, s in enumerate(str(o["teks"]).split("\n")):
        uk = min(82, 82 * 830 / lebar_teks(c, s, 82))
        text(c, s[:max(0, sisa)], -414, 196 + i * 92, uk, "#24304F", rata="l")
        if 0 <= sisa <= len(s) and o["ketik"] < 1:
            x = -414 + lebar_teks(c, s[:max(0, sisa)], uk) + 8
            box(c, x, 130 + i * 92, 7, 76, "#3F7FBF")
        sisa -= len(s) + 1
    for i, s in enumerate(o["komentar"]):
        k = back(o["maju"] - i, 0, 1)
        if k <= 0:
            continue
        uk = 104 if set(s) <= set("HA") else min(60, 60 * 720 / lebar_teks(c, s, 60))
        w = lebar_teks(c, s, uk) + 76
        c.save()
        c.translate(-300, 536 + i * 142)
        c.scale(k, k)
        _orang(c, -98, 0, 46, _WARNA[i % 4])
        box(c, -30, -56, w, 116, "#000000", 40, .15)
        box(c, -34, -60, w, 116, "#FFF3C4" if uk > 80 else "#FFFFFF", 40)
        text(c, s, 4, 21 if uk < 80 else 36, uk, "#24304F" if uk < 80 else "#D9432F", rata="l")
        c.restore()
