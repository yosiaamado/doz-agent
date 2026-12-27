"""The body every character shares: head, face, arms, torso, legs.

A character file in kit_karakter/ supplies a dict (sizes, colours) and two drawing hooks,
`rambut(c, belakang)` and `motif(c, belakang)`. Units are pixels at skala 1; the origin of a
drawn character is its hip, and hands are given relative to the base of the neck.
"""
import math

from engine.gambar import *  # noqa: F401,F403
from engine.gambar import TINTA, box, cl, col, cos, cr, el, garis, lerp, line, pi


def _mata(c, jenis, x, y, q, lx, ly, kedip, bulu):
    if jenis == "buka":
        b = max(.1, 1 - kedip)
        if b < .25:
            line(c, [(x - 14, y), (x + 14, y)], TINTA, 7)
        else:
            el(c, x, y, 12.5, 18 * b, TINTA)
            el(c, x + 4, y - 6 * b, 4.5, 5 * b, "#FFFFFF")
        if bulu:
            line(c, [(x + q * 12, y - 10), (x + q * 22, y - 18)], TINTA, 5)
    elif jenis == "lebar":
        el(c, x, y, 23, 26, "#FFFFFF")
        el(c, x + lx * .3, y + ly * .3, 10, 12, TINTA)
    elif jenis == "tutup":
        c.new_path()
        c.arc(x, y - 4, 15, .25, pi - .25)
        garis(c, TINTA, 7)
    elif jenis == "senang":
        c.new_path()
        c.arc(x, y + 8, 16, pi + .25, -.25)
        garis(c, TINTA, 8)
    elif jenis == "basah":
        el(c, x, y, 16, 21, TINTA)
        el(c, x + 5, y - 7, 6.5, 7, "#FFFFFF")
        el(c, x - 5, y + 8, 4, 4, "#FFFFFF")
        line(c, [(x - 13, y + 22), (x, y + 25), (x + 13, y + 22)], "#CDEBFF", 5, .9)
    else:
        raise ValueError(f"unknown mata {jenis!r}")


def _mulut(c, jenis, x, y, bicara):
    gelap = "#6B2430"
    if bicara > 0:
        el(c, x, y + 2, 17, 5 + 13 * bicara, gelap)
    elif jenis == "datar":
        line(c, [(x - 13, y), (x + 13, y)], TINTA, 6)
    elif jenis == "o":
        el(c, x, y + 4, 13, 16, gelap)
    elif jenis == "senyum":
        c.new_path()
        c.arc(x, y - 14, 22, .35, pi - .35)
        garis(c, TINTA, 6.5)
    elif jenis == "gemetar":
        c.new_path()
        c.move_to(x - 18, y + 3)
        c.curve_to(x - 9, y - 8, x - 4, y + 8, x, y)
        c.curve_to(x + 5, y - 8, x + 9, y + 7, x + 18, y - 2)
        garis(c, TINTA, 6)
    elif jenis == "tawa":
        c.new_path()
        c.arc(x, y - 8, 29, 0, pi)
        c.close_path()
        col(c, gelap)
        c.fill()
        box(c, x - 22, y - 8, 44, 8, "#FFFFFF")
        el(c, x, y + 13, 14, 6, "#E8604C")
    else:
        raise ValueError(f"unknown mulut {jenis!r}")


def kepala(c, C, p):
    if p["belakang"]:
        for q in (-1, 1):
            el(c, q * 92, 8, 16, 22, C["bayang"])
        C["rambut"](c, True)
        return
    if C.get("sanggul"):
        C["sanggul"](c)
    for q in (-1, 1):
        el(c, q * 90, 8, 18, 22, C["bayang"])
    el(c, 0, 0, 94, 90, C["kulit"])
    if C.get("dewasa"):  # beard shadow
        c.save()
        c.new_path()
        c.save()
        c.scale(94, 90)
        c.arc(0, 0, 1, 0, 2 * pi)
        c.restore()
        c.clip()
        el(c, 0, 64, 64, 40, C["bayang"], .55)
        c.restore()
    C["rambut"](c, False)
    lx, ly = p["lirik"][0] * 13, p["lirik"][1] * 9
    for q in (-1, 1):
        x, y = q * 35 + lx, 6 + ly
        _mata(c, p["mata"], x, y, q, lx, ly, p["kedip"], C.get("bulu_mata"))
        el(c, q * 62 + lx * .5, 36, 17, 11, "#E8604C", .32)
        by = -30 + ly * .6 - (10 if p["mata"] == "lebar" else 0)
        line(c, [(x - 15, by + q * p["alis"] * 8), (x + 15, by - q * p["alis"] * 8)], TINTA, 7)
        tetes = p["air_mata"]
        if tetes and q == 1:
            el(c, x + 8, y + 28 + tetes * 46, 8, 11, "#BFE6FF", min(1, 3 - 3 * tetes) if tetes > .66 else 1)
    _mulut(c, p["mulut"], lx * .8, 46 + ly * .7, p["bicara"])


def _lengan(c, C, sx, sy, hx_, hy, sisi):
    """Two-segment arm; the hand is pulled in when it is out of reach."""
    L = C["T"] * .62 + 28
    dx, dy = hx_ - sx, hy - sy
    d = max(1, math.hypot(dx, dy))
    if d > 2 * L * .98:
        k = 2 * L * .98 / d
        dx, dy, d = dx * k, dy * k, d * k
        hx_, hy = sx + dx, sy + dy
    L = min(L, d * .535 + 7)
    h = math.sqrt(max(0, L * L - d * d / 4))
    ex, ey = sx + dx / 2 + sisi * dy / d * h, sy + dy / 2 - sisi * dx / d * h
    w = C["w"] * .46
    line(c, [(sx, sy), (ex, ey), (hx_, hy)], C["kulit"], w * .86)
    line(c, [(sx, sy), (lerp(sx, ex, .72), lerp(sy, ey, .72))], C["baju2"], w * 1.3)
    el(c, hx_, hy, w * .62, w * .62, C["kulit"])
    return hx_, hy


def _badan(c, C):
    T, w = C["T"], C["w"]
    bw = w * (1.22 if C.get("gaun") else 1.02)
    c.new_path()
    c.move_to(-w * .5, 2)
    c.curve_to(-w * 1.05, 6, -w * 1.12, 30, -w * 1.1, 60)
    c.line_to(-bw, T + 8)
    c.curve_to(-bw * .6, T + 20, bw * .6, T + 20, bw, T + 8)
    c.line_to(w * 1.1, 60)
    c.curve_to(w * 1.12, 30, w * 1.05, 6, w * .5, 2)
    c.curve_to(w * .25, 22, -w * .25, 22, -w * .5, 2)
    c.close_path()


def tangan_santai(C):
    return [[-C["w"] - 14, C["T"] * .86], [C["w"] + 14, C["T"] * .86]]


def pose_awal(C):
    """Every value a move or a scene may change, with its resting state."""
    return dict(posisi=[0, 0], skala=1., putar=0., alfa=1., tangan=None, miring=0., kepala=[0, 0],
                hadap="depan", putar_badan=1., belakang=False, kaki=True, tangan_depan=False, napas=0.,
                mata="buka", mulut="datar", alis=0., lirik=[0, 0], kelopak=0., kedip=0., bicara=0., air_mata=0.)


def tokoh(c, C, p):
    """Draws the character with its hip at the current origin. Returns points in device
    space (hands, mouth, head box) for bubbles, attached props and the overlap check."""
    T, w = C["T"], C["w"]
    titik = {}
    c.save()
    c.rotate(p["putar"])
    c.scale(p["skala"] * (-1 if p["hadap"] == "kiri" else 1) * p["putar_badan"], p["skala"])
    c.translate(0, -T - p["napas"])
    if p["kaki"]:
        for q in (-1, 1):
            line(c, [(q * w * .48, T - 10), (q * w * .5, T + C["kaki"])],
                 C["celana"] if C.get("dewasa") else C["kulit"], w * .55)
            if not C.get("gaun"):
                line(c, [(q * w * .48, T - 10), (q * w * .5, T + C["kaki"] * .45)], C["celana"], w * .82)
            el(c, q * w * .6, T + C["kaki"] + 8, w * .5, w * .24, "#3B2A2A")
    tangan = p["tangan"] or tangan_santai(C)
    line(c, [(0, -20), (0, 16)], C["bayang"], w * .62)
    _badan(c, C)
    col(c, C["baju"])
    c.fill_preserve()
    c.save()
    c.clip()
    if C.get("motif"):
        C["motif"](c, p["belakang"])
    box(c, w * .62, 0, 200, T + 40, C["baju2"], 0, .45)
    c.restore()
    c.new_path()

    def lengan():
        for q, h, nama in zip((-1, 1), tangan, ("tangan_kiri", "tangan_kanan")):
            titik[nama] = c.user_to_device(*_lengan(c, C, q * w * .92, 34, *h, q))

    if not p["tangan_depan"]:
        lengan()
    c.save()
    c.translate(p["kepala"][0], -86 + p["kepala"][1])
    c.rotate(p["miring"])
    kepala(c, C, p)
    titik["mulut"] = c.user_to_device(0, 46)
    titik["atas"] = c.user_to_device(0, -105)
    sudut = [c.user_to_device(a, b) for a, b in ((-70, -45), (70, -45), (70, 70), (-70, 70))]
    c.restore()
    if p["tangan_depan"]:
        lengan()
    c.restore()
    titik["muka"] = (min(s[0] for s in sudut), min(s[1] for s in sudut),
                     max(s[0] for s in sudut), max(s[1] for s in sudut))
    return titik
