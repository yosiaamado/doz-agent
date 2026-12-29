import importlib.util
import os

from engine.gambar import *
from engine.rangka import pose_awal, tokoh

UNGU, UNGU2, KUNING = "#7D5A9B", "#5F4279", "#FFD84D"
OPSI = dict(video=["joget"], geser=0, maju=-1, angka="", hati=0, mati=0, tahun=2017, bingkai=True, nama=True)
_KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
_MODUL = {}


def _kit(jenis, nama):
    if (jenis, nama) not in _MODUL:
        s = importlib.util.spec_from_file_location(f"kit_{jenis}_{nama}", os.path.join(_KIT, f"kit_{jenis}", nama + ".py"))
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        _MODUL[jenis, nama] = m
    return _MODUL[jenis, nama]


def _benda(c, nama, t, x, y, k, **o):
    m = _kit("property", nama)
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    m.gambar(c, t, {**m.OPSI, "_t": t, "_isi": lambda c: None, "_catat": lambda *a: None, **o})
    c.restore()


def penari(c, t, siapa, varian, x, y, k, **pose):
    """Someone from the kit dancing on a screen; returns the head's place for a visor."""
    C = _kit("karakter", siapa).VARIAN[varian]
    p = {**pose_awal(C), "skala": k, "tangan": None, **pose}
    p["posisi"], p["ciri"] = [0, 0], C
    m = _kit("move", "joget")
    m.gerak(p, t, 1., {**m.OPSI, "laju": 2.2})
    c.save()
    c.translate(x + p["posisi"][0] * k, y + p["posisi"][1] * k)
    p["kepala"] = [0, 0]
    tokoh(c, C, p)
    c.rotate(p["putar"])
    c.scale(k, k)
    c.translate(0, -C["T"] - 86)
    c.rotate(p["miring"])
    if varian == "sandal_helm":
        _kit("property", "kaca_helm").bentuk(c)
    c.restore()


def _gang(c, w, h):
    box(c, -w / 2, -h / 2, w, h, "#8FD3EC")
    for i, (x, b, u, a) in enumerate(((-62, 62, 78, "#F2D6A2"), (4, 60, 96, "#A8D0C0"))):
        box(c, x, 34 - u, b, u, a)
        poly(c, [(x - 6, 36 - u), (x + 8, 14 - u), (x + b - 8, 14 - u), (x + b + 6, 36 - u)], ("#C5553A", "#A8452F")[i])
    box(c, -w / 2, 34, w, h, "#C9A878")
    box(c, -w / 2, 34, w, 4, "#A98658")


def _joget(c, t, w, h):
    box(c, -w / 2, -h / 2, w, h, "#F6B8C8")
    for i in range(6):
        el(c, -50 + (i * 37) % 100, -90 + (i * 53) % 190, 9 + i % 3 * 5, 9 + i % 3 * 5, "#FFFFFF", .35)
    box(c, -w / 2, 52, w, h, "#D98FA6")
    penari(c, t, "figuran", "mbak", 0, 28, .205, mata="senang", mulut="tawa")


def _jahit(c, t, w, h):
    box(c, -w / 2, -h / 2, w, h, "#F2D9A8")
    box(c, -w / 2, 30, w, h, "#A9683E")
    _benda(c, "mesin_jahit", t, 2, 32, .235, jalan=1, kain=True)
    for q, x in ((-1, -40), (1, 0)):  # hands guiding the cloth
        g = 2 * sin(t * 5)
        line(c, [(x + q * 30, 96), (x + g, 46)], "#4F9BA0", 17)
        el(c, x + g, 41, 10, 10, "#E3A877")


def _kaus_balap(c, belakang):
    box(c, -140, 70, 280, 40, "#FFF9EC")
    text(c, "7", 0, 160, 90, "#FFF9EC")


def _helm_balap(c, belakang):
    _kit("property", "helm").cangkang(c, "#D9432F", "#A93226", "7", "#FFF9EC")


def _balap(c, t, w, h):
    box(c, -w / 2, -h / 2, w, h, "#8FD3EC")
    for i in range(5):  # the crowd, flying by
        x = (i * 44 - t * 190) % 220 - 110
        box(c, x - 24, -28, 42, 34, ("#D9534F", "#F0B429", "#4E8FB8", "#57A96C", "#D97F98")[i], 5)
    box(c, -w / 2, 4, w, h, "#4A4D5C")
    for i in range(5):
        x = (i * 44 - t * 330) % 220 - 110
        box(c, x - 14, 4, 22, 7, "#FFFFFF" if i % 2 else "#D9432F")
        box(c, x - 14, 72, 26, 5, "#F4F0E4")
    c.save()
    c.translate(3 * sin(t * 6), 55)
    c.rotate(-.13)
    C = {**_kit("karakter", "figuran").VARIAN["mas"], "baju": "#D9432F", "baju2": "#A93226", "motif": _kaus_balap, "rambut": _helm_balap}
    p = {**pose_awal(C), "skala": .19, "kaki": False, "tangan": [[-60, 110], [150, 104]], "alis": 1}
    c.save()
    c.translate(-13, -30)
    tokoh(c, C, p)
    c.restore()
    _benda(c, "motor", t, 0, 0, .25, jalan=1, warna="#D9432F", penunggang="#3A3F52")
    c.restore()
    for i in range(4):
        x = (i * 61 - t * 420) % 180 - 90
        line(c, [(x, -50 + i * 33), (x + 30, -50 + i * 33)], "#FFFFFF", 2.5, .7)


def _kambing(c, t, w, h):
    _gang(c, w, h)
    _benda(c, "kambing", t, 3, 66, .235, kunyah=1)


def _helm(c, t, w, h):
    _gang(c, w, h)
    penari(c, t, "bang_jaka", "sandal_helm", 0, 28, .2)


VIDEO = {"joget": _joget, "jahit": _jahit, "balap": _balap, "kambing": _kambing, "helm": _helm}


def layar(c, t, o, w, h):
    """The app itself, centred on the origin: video, name on top, progress and viewers at the bottom."""
    v = o["video"] if isinstance(o["video"], list) else [o["video"]]
    g = cl(o["geser"], 0, len(v) - 1)
    for i, nama in enumerate(v):
        if abs(i - g) < 1:
            c.save()
            c.rectangle(-w / 2, -h / 2 + (i - g) * h, w, h)
            c.clip()
            c.translate(0, (i - g) * h)
            VIDEO[nama](c, t + i * .37, w, h)
            c.restore()
    y = -h / 2
    if o["nama"]:  # the name sits in a pill in the middle
        box(c, -34, y + 5, 68, 17, UNGU, 8)
        poly(c, [(-26, y + 9), (-18, y + 13.5), (-26, y + 18)], KUNING)
        text(c, "TIKTUK", 7, y + 17.6, 11.5, "#FFF9EC")
    b = h / 2
    if o["angka"]:
        s = str(o["angka"])
        uk = min(15, 15 * 74 / lebar_teks(c, s, 15))
        box(c, -w / 2 + 7, b - 42, w - 14, 29, "#1B1626", 8, .78)
        text(c, "DITONTON", 0, b - 32.5, 7.5, "#FFF9EC")
        text(c, s, 0, b - 18, uk, KUNING)
    if o["maju"] >= 0:
        box(c, -w / 2 + 7, b - 10, w - 14, 5, "#1B1626", 2.5, .55)
        box(c, -w / 2 + 7, b - 10, max(5, (w - 14) * cl(o["maju"])), 5, KUNING, 2.5)
    if o["hati"] > 0:
        k = o["hati"] * (1 + .08 * sin(t * 7))
        c.save()
        c.translate(0, -h * .06)
        c.scale(k, k)
        for ww, r in (("#FFFFFF", 1.18), ("#E8475F", 1)):
            c.new_path()
            c.move_to(0, 26 * r)
            c.curve_to(-44 * r, -4 * r, -26 * r, -34 * r, 0, -13 * r)
            c.curve_to(26 * r, -34 * r, 44 * r, -4 * r, 0, 26 * r)
            col(c, ww)
            c.fill()
        c.restore()


def gambar(c, t, o):
    """A phone with TikTuk open. Same size and origin as `ponsel`: 116 x 216, its middle."""
    lama = o["tahun"] < 2018
    if o["bingkai"]:
        box(c, -58, -108, 116, 216, "#ECECF0" if lama else "#23233A", 18 if lama else 24)
    x, y, w, h = (-50, -86, 100, 166) if lama and o["bingkai"] else (-52, -102, 104, 204)
    if lama and o["bingkai"]:
        box(c, -14, -100, 28, 6, "#9A9AA6", 3)
        el(c, 0, 94, 9, 9, "#C9C9D2")
    c.save()
    rr(c, x, y, w, h, 3 if lama and o["bingkai"] else 18)
    c.clip()
    c.translate(x + w / 2, y + h / 2)
    if o["mati"] < 1:
        layar(c, o["_t"], o, w, h)
    if o["mati"] > 0:
        box(c, -w, -h, 2 * w, 2 * h, "#0D0C14", 0, o["mati"])
    c.restore()
