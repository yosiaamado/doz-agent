import datetime

from engine.gambar import *

OPSI = dict(bulan=7, dari=2026, ke=2008, balik=0, lingkar=0)
_BULAN = ("JANUARI FEBRUARI MARET APRIL MEI JUNI JULI AGUSTUS SEPTEMBER OKTOBER NOVEMBER DESEMBER").split()


def _halaman(c, tahun, bulan):
    pertama = datetime.date(tahun, bulan, 1)
    geser = (pertama.weekday() + 1) % 7  # the week starts on Minggu
    jumlah = ((pertama.replace(day=28) + datetime.timedelta(days=4)).replace(day=1) - pertama).days
    box(c, -300, -330, 600, 690, "#FFF9EC", 8)
    box(c, -300, -330, 600, 150, "#D9432F", 8)
    text(c, _BULAN[bulan - 1], 0, -228, 84, "#FFF9EC")
    text(c, str(tahun), 0, -60, 150, TINTA)
    for i, d in enumerate("MSSRKJS"):
        text(c, d, -228 + i * 76, 10, 30, "#D9432F" if i == 0 else "#8A7A70")
    for d in range(1, jumlah + 1):
        k = d - 1 + geser
        text(c, str(d), -228 + (k % 7) * 76, 64 + (k // 7) * 56, 34, "#D9432F" if k % 7 == 0 else "#4A3A38")


def gambar(c, t, o):
    box(c, -296, -309, 600, 690, "#1E4A3E", 10, .35)
    el(c, 0, -385, 13, 13, "#6B4A3A")
    line(c, [(-160, -330), (0, -385), (160, -330)], "#6B4A3A", 6)
    n = abs(o["dari"] - o["ke"])
    arah = 1 if o["ke"] >= o["dari"] else -1
    tahun = lambda k: o["dari"] + arah * int(cl(k, 0, n))
    u = cl(o["balik"]) ** 1.25 * n
    k = min(n, int(u))
    jalan = 0 < u and k < n
    _halaman(c, tahun(k + 1 if jalan else k), o["bulan"])
    if jalan:
        for q in (0, 1):  # two pages in the air at a time
            f, i = u - k + q, k - q
            if i < 0:
                continue
            sisi = 1 if i % 2 else -1
            c.save()
            c.translate((260 + 90 * (i % 3)) * f * sisi, -f * f * 200 + f ** 3 * 500)
            c.rotate(f * .8 * sisi)
            c.scale(1, 1 - .35 * f)
            _halaman(c, tahun(i), o["bulan"])
            c.restore()
    for q in (-1, 1):
        line(c, [(q * 160, -345), (q * 160, -303)], "#4A3A38", 14)
    if o["lingkar"] > 0:
        c.save()
        c.translate(0, -110)
        c.scale(1.25, .6)
        c.rotate(-.08)
        c.new_path()
        c.arc(0, 0, 190, -2, -2 + 2 * pi * 1.03 * o["lingkar"])
        c.restore()
        garis(c, "#D9432F", 13)
