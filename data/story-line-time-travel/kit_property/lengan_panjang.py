import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_arloji_lengan", os.path.join(os.path.dirname(os.path.abspath(__file__)), "arloji.py"))
_arloji = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_arloji)

OPSI = dict(tangan=[[-96, 182], [96, 182]], T=212, w=82, warna="#276D66", manset="#1F5953", kulit="#D99A68",
            tarik=[1, 1], jam="", sisi="dua", utuh=False, jam_atas=False, bekas=False)


def siku(T, w, q, hx, hy):
    """Shoulder, elbow and hand of the body in engine/rangka.py, so that a sleeve lies exactly on its arm."""
    sx, sy, L = q * w * .92, 34, T * .62 + 28
    dx, dy = hx - sx, hy - sy
    d = max(1, math.hypot(dx, dy))
    if d > 2 * L * .98:
        k = 2 * L * .98 / d
        dx, dy, d = dx * k, dy * k, d * k
    L = min(L, d * .535 + 7)
    h = math.sqrt(max(0, L * L - d * d / 4))
    return (sx, sy), (sx + dx / 2 + q * dy / d * h, sy + dy / 2 - q * dx / d * h), (sx + dx, sy + dy)


def gambar(c, t, o):
    """Long sleeves over the bare forearms of a character. Origin: his hip."""
    T, w = o["T"], o["w"]
    c.translate(0, -T)
    tebal = w * .46
    for i, q in enumerate((-1, 1)):
        if o["sisi"] not in ("dua", ("kiri", "kanan")[i]):
            continue
        S, E, H = siku(T, w, q, *o["tangan"][i])
        if o["utuh"] and q > 0:  # the whole arm, elbow always outwards: a raised hand beside the head
            m = ((S[0] + H[0]) / 2, (S[1] + H[1]) / 2)
            if E[0] < m[0]:
                E = (2 * m[0] - E[0], 2 * m[1] - E[1])
            line(c, [S, (62, 76)], o["warna"], 54)  # over the hand the body keeps there
            line(c, [E, H], o["kulit"], tebal * .86)
        u = lerp(.12, .84, o["tarik"][i])
        P = (lerp(E[0], H[0], u), lerp(E[1], H[1], u))
        a = math.atan2(H[1] - E[1], H[0] - E[0])
        if o["jam"] and q > 0 and not o["jam_atas"]:
            c.save()
            c.translate(lerp(E[0], H[0], .6), lerp(E[1], H[1], .6))
            c.rotate(a)
            c.rectangle(math.hypot(P[0] - E[0], P[1] - E[1]) - .6 * math.hypot(H[0] - E[0], H[1] - E[1]), -90, 200, 180)
            c.clip()  # what the cuff has passed is under the sleeve
            box(c, -13, -23, 26, 46, "#7A4B34", 5)
            c.rotate(pi / 2)
            c.scale(.23, .23)
            _arloji.gambar(c, t, dict(_arloji.OPSI, tali=False, tahun="", jam=o["jam"], gores=True))
            c.restore()
        line(c, [S, E, P], o["warna"], tebal * 1.3)
        c.save()
        c.translate(*P)
        c.rotate(a)
        box(c, -7, -tebal * .7, 20, tebal * 1.4, o["manset"], 7)
        c.restore()
        if o["jam"] and q > 0 and o["jam_atas"]:  # on the bare wrist, over the cuff, the dial upright
            c.save()
            c.translate(lerp(E[0], H[0], .57), lerp(E[1], H[1], .57))
            c.rotate(a)
            box(c, -13, -23, 26, 46, "#7A4B34", 5)
            c.rotate(-a)
            c.scale(.19, .19)
            _arloji.gambar(c, t, dict(_arloji.OPSI, tali=False, tahun="", jam=o["jam"], gores=True))
            c.restore()
        if o["bekas"] and q > 0:  # the watch is off: a pale band where it sat for ten years
            c.save()
            c.translate(lerp(E[0], H[0], .57), lerp(E[1], H[1], .57))
            c.rotate(a)
            box(c, -12, -tebal * .43, 24, tebal * .86, "#F3CBA0", 4)
            c.restore()
        el(c, *H, tebal * .62, tebal * .62, o["kulit"])
