import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_kantong", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kantong_rahasia.py"))
_kantong = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_kantong)

OPSI = dict(tahun=2015, layar="ikon", warna="#E8743B", sisi="depan", nama="", tanggal="", jam="", maju=0, angka="0", siluet="", retak=False)
_IKON = ("#F07A3C", "#3FA66B", "#8FC7D8", "#D9432F", "#F0B429")


def gambar(c, t, o):
    lama = o["tahun"] < 2018
    if o["siluet"]:
        box(c, -58, -108, 116, 216, o["siluet"], 20)
        return
    box(c, -58, -108, 116, 216, "#ECECF0" if lama else "#23233A", 18 if lama else 24)
    if o["sisi"] == "belakang":  # the back, as seen when someone holds it to the ear
        el(c, -34, -86, 11, 11, "#6E6E7A")
        el(c, -34, -86, 5, 5, "#23233A")
        el(c, 0, -20, 15, 15, "#C9C9D2" if lama else "#3A3A55")
        return
    x, y, w, h = (-50, -82, 100, 158) if lama else (-52, -102, 104, 204)
    if lama:
        box(c, -14, -97, 28, 6, "#9A9AA6", 3)
        el(c, 0, 92, 10, 10, "#C9C9D2")
    c.save()
    rr(c, x, y, w, h, 3 if lama else 18)
    c.clip()
    jenis = o["layar"]
    box(c, x, y, w, h, {"peta": "#DDEBD0", "chat": "#F3EAD9", "toko": "#FFF9EC", "mati": "#15151F", "suara": "#1D2B3A", "foto": "#FFF3DB", "telepon": "#2F6F8F", "tanggal": "#3F7FBF", "ojek": "#DDEBD0", "bintang": "#FFF9EC", "launching": o["warna"], "pesanan": "#FFF9EC", "grup": "#F3EAD9", "sangu": o["warna"], "saldo": "#FFF9EC", "kantong": "#FFF9EC", "berita": "#FFFDF6"}.get(jenis, "#4FA8D8"))
    if jenis == "ikon":
        for i in range(12):
            box(c, x + 12 + i % 3 * 28, y + 18 + i // 3 * 32, 21, 21, _IKON[(i * 2) % 5], 5)
    elif jenis == "peta":
        for a, b in (((x, y + 40), (x + w, y + 70)), ((x + 30, y), (x + 48, y + h)), ((x, y + 128), (x + w, y + 104))):
            line(c, [a, b], "#FFFFFF", 10)
        line(c, [(x + 42, y + 116), (x + 38, y + 56), (x + 76, y + 64)], o["warna"], 7)
        el(c, x + 42, y + 116, 9, 9, "#3F7FBF")
        el(c, x + 76, y + 52, 12, 12, "#D9432F")
        poly(c, [(x + 66, y + 58), (x + 86, y + 58), (x + 76, y + 74)], "#D9432F")
        el(c, x + 76, y + 52, 4, 4, "#FFFFFF")
    elif jenis == "chat":
        box(c, x, y, w, 24, o["warna"])
        for i, (kiri, q) in enumerate(((1, 58), (0, 46), (1, 40), (0, 62))):
            if t > i * .5 - .01:
                box(c, x + 8 if kiri else x + w - 8 - q, y + 34 + i * 29, q, 21, "#FFFFFF" if kiri else "#CDE8B5", 8)
    elif jenis == "toko":
        box(c, x, y, w, 26, o["warna"])
        for i in range(4):
            X, Y = x + 8 + i % 2 * 45, y + 34 + i // 2 * 60
            box(c, X, Y, 39, 34, _IKON[(i * 2 + 1) % 5], 5)
            box(c, X, Y + 39, 30, 6, "#8A7A70", 3)
            box(c, X, Y + 48, 20, 6, o["warna"], 3)
    elif jenis == "suara":  # a voice message: who sent it, their picture (`isi`), the wave filling up
        el(c, 0, -34, 45, 45, "#FFF9EC")
        el(c, 0, -34, 42, 42, "#F3C9B5")
        c.save()
        c.new_path()
        c.arc(0, -34, 42, 0, 2 * pi)
        c.clip()
        c.translate(0, -34)
        o["_isi"](c)
        c.restore()
        text(c, str(o["nama"]), 0, 32, 16, "#FFF9EC")
        box(c, x + 6, 42, w - 12, 32, o["warna"], 16)
        el(c, x + 22, 58, 10, 10, "#FFF9EC")
        poly(c, [(x + 19, 53), (x + 19, 63), (x + 28, 58)], o["warna"])
        for i in range(12):
            q = 4 + 15 * abs(sin(i * 1.9 + 1))
            box(c, x + 38 + i * 4.7, 58 - q / 2, 2.8, q, "#FFF9EC", 1.4, 1 if i / 12 < o["maju"] else .4)
    elif jenis == "foto":  # a picture over the whole screen
        o["_isi"](c)
    elif jenis == "telepon":  # a call: the other one's picture (`isi`), name, red button
        el(c, 0, -24, 44, 44, "#FFF9EC")
        c.save()
        c.new_path()
        c.arc(0, -24, 40, 0, 2 * pi)
        c.clip()
        el(c, 0, -24, 41, 41, "#F3C9B5")
        c.translate(0, -24)
        o["_isi"](c)
        c.restore()
        text(c, str(o["nama"]), 0, 37, 15, "#FFF9EC")
        el(c, 0, 57, 13, 13, "#D9432F")
        line(c, [(-6, 58), (0, 55), (6, 58)], "#FFF9EC", 5)
    elif jenis == "ojek":  # a ride on its way: company in the header, the motorcycle's dot on its route (`maju`)
        jalur = [(x + 8, y + 146), (x + 34, y + 128), (x + 30, y + 88), (x + 74, y + 82), (x + 72, y + 62)]
        for a, b in (((x, y + 60), (x + w, y + 48)), ((x, y + 112), (x + w, y + 128)), ((x + 58, y), (x + 50, y + h))):
            line(c, [a, b], "#FFFFFF", 9)
        line(c, jalur, o["warna"], 6)
        poly(c, [(x + 61, y + 48), (x + 83, y + 48), (x + 72, y + 64)], "#D9432F")
        el(c, x + 72, y + 44, 11, 11, "#D9432F")
        el(c, x + 72, y + 44, 4, 4, "#FFFFFF")
        u = cl(o["maju"]) * (len(jalur) - 1)
        i = min(len(jalur) - 2, int(u))
        X, Y = (lerp(jalur[i][j], jalur[i + 1][j], u - i) for j in (0, 1))
        el(c, X, Y, 15, 15, "#FFFFFF")
        for q in (-6, 6):
            el(c, X + q, Y + 4, 4, 4, TINTA)
        line(c, [(X - 6, Y - 1), (X + 3, Y - 1), (X + 7, Y - 7)], o["warna"], 4)
        box(c, x, y, w, 32, o["warna"])
        text(c, str(o["nama"]), 0, y + 24, 23, "#FFFFFF")
    elif jenis == "bintang":  # rating a ride: `maju` 0 to 1 lights five stars
        box(c, x, y, w, 40, o["warna"])
        text(c, str(o["nama"]), 0, y + 29, 26, "#FFFFFF")
        n = int(o["maju"] * 5 + .01)
        for i in range(5):
            bx, by = (-30 + i * 30, y + 80) if i < 3 else (-15 + (i - 3) * 30, y + 112)
            bintang(c, bx, by, 16, "#F0B429" if i < n else "#DAD2C2")
    elif jenis == "launching":  # an app's opening day: bag, name, ribbon
        for i in range(12):
            a = i * pi / 6 + o["_t"] * .25
            poly(c, [(0, -34), (190 * cos(a), -34 + 190 * sin(a)), (190 * cos(a + .26), -34 + 190 * sin(a + .26))], "#FFFFFF", .13)
        el(c, 0, -34, 32, 32, "#FFF9EC")
        c.new_path()
        c.arc(0, -46, 8, pi, 2 * pi)
        garis(c, o["warna"], 4)
        poly(c, [(-16, -46), (16, -46), (19, -19), (-19, -19)], o["warna"])
        c.new_path()
        c.arc(0, -37, 8, .2, pi - .2)
        garis(c, "#FFF9EC", 3)
        text(c, str(o["nama"]), 0, 26, min(29, 29 * 90 / lebar_teks(c, str(o["nama"]) or "-", 29)), "#FFF9EC")
        box(c, x, 36, w, 26, "#FFD84D")
        text(c, "LAUNCHING", 0, 54.5, 15.5, "#7A2E1E")
    elif jenis == "pesanan":  # the seller's page: how many orders (`angka`)
        box(c, x, y, w, 34, o["warna"])
        text(c, str(o["nama"]), 0, y + 24, 19, "#FFFFFF")
        text(c, "PESANAN", 0, y + 58, 17, "#8A7A70")
        s = str(o["angka"])
        text(c, s, 0, y + 124, min(76, 76 * 84 / lebar_teks(c, s or "0", 76)), "#D9432F" if s == "0" else "#2E8453")
        box(c, -30, y + 136, 60, 6, "#DAD2C2", 3)
    elif jenis == "grup":  # a group chat: one picture sent (`isi`, about 62 x 62), then the thumbs come in (`maju`)
        box(c, x, y, w, 30, o["warna"])
        text(c, str(o["nama"]), 0, y + 21, min(17, 17 * 88 / lebar_teks(c, str(o["nama"]) or "-", 17)), "#FFFFFF")
        box(c, x + 26, y + 36, 68, 68, "#CDE8B5", 8)
        c.save()
        c.translate(x + 60, y + 70)
        o["_isi"](c)
        c.restore()
        n = o["maju"] * 6
        for i in range(6):
            if n > i + .01:
                X, Y = x + 7 + i % 3 * 30, y + 110 + i // 3 * 23
                box(c, X, Y, 26, 19, "#FFFFFF", 7)
                text(c, ("MAU", "+1", "2 ya", "ikut", "MAU", "+1")[i], X + 13, Y + 13.5, 9.5, "#2B3450")
    elif jenis == "sangu":  # the payment app: wallet, name, one button; `maju` 0 to 1 shows the tick of a payment
        box(c, -34, y + 34, 68, 50, "#FFF9EC", 9)
        box(c, 6, y + 50, 34, 18, o["warna"], 7)
        el(c, 16, y + 59, 4.5, 4.5, "#FFF9EC")
        text(c, str(o["nama"]) or "SANGU", 0, y + 112, min(29, 29 * 92 / lebar_teks(c, str(o["nama"]) or "SANGU", 29)), "#FFE08A")
        box(c, -38, y + 124, 76, 24, "#FFF9EC", 11)
        text(c, "BAYAR", 0, y + 142, 17, o["warna"])
        if o["maju"] > 0:
            r = 40 * back(o["maju"], 0, 1)
            el(c, 0, y + 72, r, r, "#3FA66B")
            line(c, [(-.45 * r, y + 72), (-.1 * r, y + 72 + .35 * r), (.5 * r, y + 72 - .35 * r)], "#FFF9EC", max(1, .2 * r))
    elif jenis in ("saldo", "kantong"):  # what is in the wallet; `kantong`: the secret pocket, `maju` 0 to 1 locks it
        box(c, x, y, w, 26, o["warna"])
        text(c, "SANGU", 0, y + 20, 18, "#FFE08A")
        if jenis == "saldo":
            text(c, "UANG SAYA", 0, y + 56, 14, "#8A7A70")
            text(c, str(o["angka"]), 0, y + 90, min(30, 30 * 92 / lebar_teks(c, str(o["angka"]) or "0", 30)), "#2E8453")
            box(c, -38, y + 116, 76, 24, o["warna"], 11)
            text(c, "BAYAR", 0, y + 134, 17, "#FFF9EC")
        else:
            m = cl(o["maju"])
            text(c, str(o["angka"]) if m < .5 else "KOSONG", 0, y + 46, 18 if m < .5 else 17, "#2E8453" if m < .5 else "#D9432F")
            c.save()
            c.translate(0, y + 97)
            c.scale(.275, .275)
            _kantong.tas(c, m, cl(1 - m * 2.2), "#7A4B9A", "#5C3678")
            c.restore()
            box(c, -38, y + 130, 76, 24, "#D9432F", 9)
            text(c, "KODE", 0, y + 148, 17, "#FFF9EC")
    elif jenis == "berita":  # a news page: red header, the headline (`nama`, line breaks allowed), a picture
        box(c, x, y, w, 24, "#D9432F")
        text(c, "BERITA", 0, y + 18, 17, "#FFF9EC")
        br = str(o["nama"]).split("\n")
        for i, s in enumerate(br):
            text(c, s, 0, y + 45 + i * 20, min(20, 20 * 92 / lebar_teks(c, s or "-", 20)), "#23233A" if i % 2 == 0 else "#2E8453")
        yb = y + 34 + len(br) * 20
        box(c, x + 6, yb, w - 12, h - (yb - y) - 7, o["warna"], 5)
        box(c, -14, yb + 7, 28, 20, "#FFF9EC", 4)
        box(c, 3, yb + 13, 14, 8, o["warna"], 3)
        text(c, "SANGU", 0, yb + 42, 15, "#FFE08A")
    elif jenis == "tanggal":  # lock screen
        el(c, x + w, y + h, 92, 80, "#6FA8DC")
        el(c, x, y + h, 60, 44, "#8FC7D8")
        text(c, str(o["jam"]), 0, y + 36, 26, "#FFF9EC")
        for i, s in enumerate(str(o["tanggal"]).split("\n")):
            text(c, s, 0, y + 66 + i * 32, 24 if i == 0 else 36, "#FFFFFF" if i == 0 else "#FFE08A")
    if o["retak"]:  # a cracked screen
        for a in ((-10, -8), (34, 30), (-44, 44), (44, -46), (-40, -52), (6, 70), (0, -78)):
            line(c, [(8, -20), (lerp(8, a[0], .5) + 5, lerp(-20, a[1], .5) - 4), a], "#E9EDF5" if jenis == "mati" else "#5B6275", 1.8 if jenis == "mati" else 1.1, 1 if jenis == "mati" else .7)
        for r in (13, 27):
            line(c, [(8 + r * cos(i * pi / 4 + .3), -20 + r * sin(i * pi / 4 + .3) * (1 + .2 * (i % 2))) for i in range(7)], "#E9EDF5" if jenis == "mati" else "#5B6275", 1.3 if jenis == "mati" else .8, 1 if jenis == "mati" else .7)
    c.restore()
    if not lama:
        box(c, -16, -96, 32, 9, "#15151F", 4)
