import importlib.util
import os

from engine.gambar import *

_d = os.path.dirname(os.path.abspath(__file__))


def _ambil(n):
    s = importlib.util.spec_from_file_location("kit_tos_" + n, os.path.join(_d, n + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_arloji, _telapak = _ambil("arloji"), _ambil("telapak_tos")
OPSI = dict(tangan=[225, -190], T=212, w=82, sisi="kanan", buka=1, warna="#222A42", manset="#FFFFFF", kulit="#D99A68", bayang="#BC7D4E",
            jam="", panjang=.42, besar=.2, tekuk=0)


def gambar(c, t, o):
    """One whole arm that can go up beside the head: sleeve, cuff, wrist, watch, open palm in one line. Origin: the hip."""
    T, w, q = o["T"], o["w"], 1 if o["sisi"] == "kanan" else -1
    c.translate(0, -T)
    S, H, A = (q * w * .92, 34), list(o["tangan"]), T * .62 + 28
    dx, dy = H[0] - S[0], H[1] - S[1]
    d = max(1, math.hypot(dx, dy))
    if d > 1.96 * A:
        k = 1.96 * A / d
        dx, dy, d = dx * k, dy * k, 1.96 * A
        H = [S[0] + dx, S[1] + dy]
    L = min(A, d * .535 + 7)
    # the elbow points outwards while the hand is down, and downwards once it is up; straight in between
    arah = 1 - 2 * ease(math.atan2(-dy, abs(dx)), -1.0, .1)
    h = math.sqrt(max(0, L * L - d * d / 4)) * arah
    E = (S[0] + dx / 2 + q * dy / d * h, S[1] + dy / 2 - q * dx / d * h)
    a = math.atan2(H[1] - E[1], H[0] - E[0])
    tebal = w * .46
    di = lambda u: (lerp(E[0], H[0], u), lerp(E[1], H[1], u))
    line(c, [E, H], o["kulit"], tebal * .86)
    P = di(o["panjang"]) if o["panjang"] > 0 else (lerp(S[0], E[0], .72), lerp(S[1], E[1], .72))
    if o["panjang"] > 0:
        line(c, [S, E, P], o["warna"], tebal * 1.3)
    else:  # a short sleeve
        line(c, [S, E], o["kulit"], tebal * .86)
        line(c, [S, P], o["warna"], tebal * 1.3)
    if o["manset"] and o["panjang"] > 0:
        c.save()
        c.translate(*P)
        c.rotate(a)
        box(c, -8, -tebal * .7, 18, tebal * 1.4, o["manset"], 7)
        c.restore()
    if o["jam"]:
        M = di((o["panjang"] + 1) / 2 + .03)
        c.save()
        c.translate(*M)
        c.rotate(a)
        box(c, -13, -tebal * .5, 26, tebal, "#7A4B34", 5)
        c.rotate(-a)  # the dial stands upright for whoever watches
        c.scale(o["besar"], o["besar"])
        _arloji.gambar(c, t, dict(_arloji.OPSI, tali=False, tahun="", jam=o["jam"], gores=True))
        c.restore()
    c.save()
    c.translate(*H)
    n = cl(o["buka"])
    if n < 1:
        el(c, 0, 0, tebal * .62, tebal * .62, o["kulit"])
    if n > 0:
        c.rotate(a + pi / 2 - o["tekuk"] * q)
        c.translate(0, -14)
        c.scale(.84 * (.4 + .6 * n), .84 * (.4 + .6 * n))
        _telapak.gambar(c, t, dict(_telapak.OPSI, kulit=o["kulit"], bayang=o["bayang"], arah=o["sisi"]))
    c.restore()
