import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_kursi_suara", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kursi_plastik.py"))
_kursi = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_kursi)

OPSI = dict(judul="10 SUARA", jadi=1, bagi=1, tindih=0, pilih="", kuat=1)
WARNA = {None: ("#E3D5B4", "#BFAE86"), True: ("#AAB2C6", "#7C8498"), False: ("#4FB36F", "#2E8453")}


def kursi(c, dia):
    """One chair: `dia` True is Pak Wira's, False is ours, None nobody's yet. Origin: its seat, 244 wide."""
    a, b = WARNA[dia]
    _kursi.gambar(c, 0, dict(warna=a, gelap=b))


def gambar(c, t, o):
    """Ten votes as ten chairs on a card: six his, four ours. Origin: its middle; 930 x 350."""
    g, d, m = o["bagi"], o["tindih"], str(o["pilih"])
    box(c, -465, -165, 930, 350, "#000000", 30, .25)
    box(c, -465, -175, 930, 350, "#FFF9EC", 30)
    box(c, -457, -167, 914, 334, "#24304F", 25)
    text(c, str(o["judul"]), 0 if d <= 0 else lerp(0, -190, ease(d, 0, .4)), -112, 50, "#FFF9EC")
    s, detak = .315, o["_t"] * 9
    n = o["jadi"] * 10
    x0 = lambda i: lerp(-374 + i * 83, -392 + i * 80 + (56 if i > 5 else 0), g)
    y0 = 24
    for i in list(range(6, 10)) + list(range(6)):  # ours first: his may land on top of them
        k = back(n, i, 1) if n < i + 1 else 1
        if k <= 0:
            continue
        dia = i < 6
        x, y, sx, sy, a = x0(i), y0, s, s, 1
        if dia and d > 0:
            u = ease(cl(d * 1.9 - (5 - i) * .16), 0, 1)
            tx = x0(6 + i) if i < 4 else x0(7 + (i - 4)) + 8
            ty = -16 if i < 4 else -58
            x, y = lerp(x, tx, u), lerp(y, ty, u) - 90 * sin(u * pi)
            sx = sy = lerp(s, .27, u)
        elif d > .45:
            v = ease(d, .45, .8)
            sy, sx, y = lerp(s, .1, v), lerp(s, .36, v), lerp(y0, y0 + 50, v)
        if m:
            if (m == "dia") == dia:
                y -= 13 * abs(sin(detak + i * .5)) * o["kuat"]
            else:
                a = .3
        warna = None if g <= 0 else dia
        c.save()
        c.translate(x, y)
        c.scale(sx * k, sy * k)
        if a < 1:
            c.push_group()
        kursi(c, warna if g >= .5 or g <= 0 else (dia if (i % 3) / 6 < g else None))
        if a < 1:
            c.pop_group_to_source()
            c.paint_with_alpha(a)
        c.restore()
    if g > 0:
        for dia, x, teks, w in ((True, -192, "PAK WIRA 6", "#C9CFDD"), (False, 264, "KAMI 4", "#7FE09B")):
            a = g * (.35 if m and (m == "dia") != dia else 1)
            text(c, teks, x, 154, 60, w, a=a)
    o["_catat"]("papan suara", -465, -175, 465, 175)
