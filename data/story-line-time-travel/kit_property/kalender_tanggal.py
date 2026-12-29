import calendar

from engine.gambar import *

OPSI = dict(bulan=7, tahun=2018, tanggal=8, lingkar=0, coret_dari=0, coret=0, teks="", muncul_teks=1)
_NAMA = ("JANUARI", "FEBRUARI", "MARET", "APRIL", "MEI", "JUNI", "JULI", "AGUSTUS", "SEPTEMBER", "OKTOBER", "NOVEMBER", "DESEMBER")


def gambar(c, t, o):
    """One month on the wall, weekdays calculated, Sunday last and red. Origin: its middle; 860 x 800."""
    w, h = 860, 800
    box(c, -w / 2 + 8, -h / 2 + 12, w, h, "#000000", 22, .2)
    box(c, -w / 2, -h / 2, w, h, "#FFFDF6", 22)
    box(c, -w / 2, -h / 2, w, 150, "#2F6F8F", 22)
    box(c, -w / 2, -h / 2 + 100, w, 50, "#2F6F8F")
    text(c, f"{_NAMA[int(o['bulan']) - 1]} {int(o['tahun'])}", 0, -h / 2 + 104, 84, "#FFF9EC")
    for i, n in enumerate(("SEN", "SEL", "RAB", "KAM", "JUM", "SAB", "MIN")):
        text(c, n, -360 + i * 120, -h / 2 + 208, 40, "#D9432F" if i == 6 else "#6B7487")
    minggu = calendar.Calendar(0).monthdayscalendar(int(o["tahun"]), int(o["bulan"]))
    d = min(96, 480 / len(minggu))
    for j, m in enumerate(minggu):
        for i, n in enumerate(m):
            if not n:
                continue
            x, y = -360 + i * 120, -h / 2 + 284 + j * d
            text(c, str(n), x, y + 20, 58, "#D9432F" if i == 6 else TINTA)
            u = cl(o["coret"] - n + 1)
            if n >= o["coret_dari"] > 0 and u > 0:
                line(c, [(x - 38, y + 26), (x - 38 + 76 * u, y + 26 - 52 * u)], "#D9432F", 10)
            if n == o["tanggal"] and o["lingkar"] > 0:
                c.new_path()
                c.save()
                c.translate(x, y)
                c.scale(1.25, 1)
                c.arc(0, 0, 47, -2.2, -2.2 + 2 * pi * 1.04 * o["lingkar"])
                c.restore()
                garis(c, "#D9432F", 13)
    if o["teks"] and o["muncul_teks"] > 0:
        k = o["muncul_teks"]
        c.save()
        c.translate(0, h / 2 - 8)
        c.scale(k, k)
        l = lebar_teks(c, str(o["teks"]), 80) + 90
        box(c, -l / 2, -64, l, 128, "#FFF9EC", 34)
        box(c, -l / 2 + 8, -56, l - 16, 112, "#D9432F", 28)
        text(c, str(o["teks"]), 0, 29, 80, "#FFF9EC")
        c.restore()
