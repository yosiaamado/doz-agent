import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_pelaminan2", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_latar", "pelaminan.py"))
_p = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_p)
OPSI = dict(nama="RATIH & BAYU", tanggal=["21 OKT", "18 NOV", "16 DES", "13 JAN", "10 FEB", "10 MAR", "14 APR"], langkah=0, lingkar=0, tangan="",
            kulit="#D99A68", lengan="#276D66", jari="")
_POS = [(0, -40)] + [(-145, 74), (145, 74), (-145, 166), (145, 166), (-145, 258), (145, 258), (0, 348)]


def _tulis(c, s, x, y, uk, warna, u):
    """The date appears from left to right, as if it were written."""
    w = lebar_teks(c, s, uk)
    c.save()
    c.rectangle(x - w / 2 - 10, y - uk, (w + 20) * u, uk * 1.5)
    c.clip()
    text(c, s, x, y, uk, warna)
    c.restore()
    return x - w / 2 + w * u


def gambar(c, t, o):
    """The wedding invitation whose date moves. `langkah` n: n dates are crossed out and the next one is written; n.5: crossed, nothing new yet.
    Origin: its middle; 660 x 860."""
    box(c, -322, -418, 660, 860, "#000000", 20, .2)
    box(c, -330, -430, 660, 860, "#F6E7C4", 20)
    rr(c, -306, -406, 612, 812, 14)
    c.set_line_width(8)
    col(c, "#C98F2B")
    c.stroke()
    for x, y, b in ((-248, -362, 2), (248, -362, 5), (-250, 366, 9), (250, 366, 4)):
        _p.bunga(c, x, y, 1.05, 10, b)
    text(c, "UNDANGAN NIKAH", 0, -262, 52, "#7A2B3C")
    text(c, str(o["nama"]), 0, -166, min(100, 100 * 540 / lebar_teks(c, str(o["nama"]), 100)), "#B98A35")
    text(c, "MINGGU,", 0, -112, 38, "#7A2B3C")
    k, ujung = o["langkah"], None
    tgl = [str(x) for x in o["tanggal"]]
    for i, s in enumerate(tgl):
        x, y = _POS[i]
        uk = 74 if i == 0 else 66
        tulis = 1 if i == 0 else cl((k - i + .5) / .42)  # written in the second half of the step before
        if tulis <= 0:
            continue
        q = _tulis(c, s, x, y, uk, "#7A2B3C" if i == 0 else "#2F5BB0", tulis)
        if 0 < tulis < 1:
            ujung = (q, y - 14)
        coret = cl((k - i) / .42)
        if coret > 0:
            w = lebar_teks(c, s, uk) / 2 + 14
            a, b = (x - w, y - 12), (x + w, y - 40)
            e = (lerp(a[0], b[0], coret), lerp(a[1], b[1], coret))
            line(c, [a, e], "#D9432F", 13)
            if coret < 1:
                ujung = e
    if o["lingkar"] > 0:  # the last one is kept: a green ring
        x, y = _POS[len(tgl) - 1]
        c.save()
        c.translate(x, y - 22)
        c.new_path()
        c.save()
        c.scale(1, .3)
        c.arc(0, 0, lebar_teks(c, tgl[-1], 66) / 2 + 42, -2.2, -2.2 + 2 * pi * 1.03 * o["lingkar"])
        c.restore()
        garis(c, "#2E8453", 11)
        c.restore()
    if o["tangan"]:  # the hand that holds the pen; it rests below the last stroke
        n = int(k + 1e-6)
        diam = _POS[min(n if k - n < .5 else n + 1, len(tgl) - 1)]
        X, Y = ujung or (diam[0] + 120, diam[1] + 20)
        c.save()
        c.translate(X, Y)
        line(c, [(168, 214), (1330, 1818)], o["lengan"], 150)  # long enough to leave the frame from any date
        line(c, [(118, 146), (160, 202)], o["kulit"], 104)
        line(c, [(6, 8), (112, 40)], "#2F5BB0", 20)
        line(c, [(0, 0), (12, 10)], "#24304F", 9)
        line(c, [(112, 40), (190, 64)], "#2F5BB0", 20)
        el(c, 112, 112, 68, 60, o["kulit"])
        for i in range(3):
            line(c, [(128 - i * 6, 82 + i * 30), (66 + i * 6, 70 + i * 34)], o["kulit"], 36)
            line(c, [(124, 100 + i * 31), (76 + i * 6, 89 + i * 34)], "#000000", 4, .14)
        line(c, [(110, 70), (52, 36)], o["kulit"], 34)
        c.restore()
    if o["jari"]:
        for i in range(4):
            line(c, [(366, 130 + i * 50), (300, 124 + i * 50)], o["jari"], 48)
