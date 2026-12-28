from engine.gambar import *

OPSI = dict(kunci=1, uang=0, kode=0, tekan=0, kertas=False, gambar=1, warna="#7A4B9A", gelap="#5C3678", nilai="50.000", jari="", lengan="")


def tas(c, kunci, uang, warna, gelap, tinta="#F0B429", nilai="50.000"):
    """A drawstring bag with a padlock. Origin: its middle, about 200 wide, 230 high. `kunci` 0 open, 1 shut."""
    if uang > 0:  # notes stick out of the top
        for x, r in ((-26, -.2), (24, .16), (0, 0)):
            c.save()
            c.translate(x, -92 - 26 * uang)
            c.rotate(r)
            box(c, -30, -46, 60, 100, "#3FA66B", 6)
            box(c, -22, -38, 44, 84, "#FFF9EC", 4, .35)
            c.restore()
    q = lerp(1, .5, kunci)
    poly(c, [(-70 * q, -112), (-32 * q, -96), (0, -114), (34 * q, -96), (70 * q, -112), (46, -58), (-46, -58)], warna)
    c.new_path()
    c.move_to(-44, -62)
    c.curve_to(-120, -20, -122, 104, -60, 114)
    c.line_to(60, 114)
    c.curve_to(122, 104, 120, -20, 44, -62)
    c.close_path()
    col(c, warna)
    c.fill_preserve()
    c.save()
    c.clip()
    el(c, 104, 30, 48, 110, gelap, .6)
    c.restore()
    line(c, [(-48, -60), (48, -60)], tinta, 13)
    if kunci > .02:
        c.save()
        c.translate(0, 26 + 16 * (1 - kunci))
        c.new_path()
        c.arc(0, -20, 25, pi, 2 * pi)
        garis(c, "#C9CEDA", 11)
        for s in (-1, 1):
            line(c, [(s * 25, -20), (s * 25, 0)], "#C9CEDA", 11)
        box(c, -40, -6, 80, 62, "#F0B429", 12)
        el(c, 0, 18, 10, 10, "#3B2747")
        line(c, [(0, 18), (0, 38)], "#3B2747", 9)
        c.restore()


def _coret(c, titik, u, w=9):
    """A pen line drawn as far as `u`."""
    n = max(0, min(1, u)) * (len(titik) - 1)
    if n <= 0:
        return
    i = int(n)
    p = list(titik[:i + 1])
    if i < len(titik) - 1:
        p.append(tuple(lerp(titik[i][j], titik[i + 1][j], n - i) for j in (0, 1)))
    if len(p) > 1:
        line(c, p, "#2B4A9A", w)


def _kertas(c, o):
    """The same bag as a pen sketch on Arga's paper, with the button KODE under it: 420 x 560."""
    box(c, -200, -268, 420, 560, "#000000", 8, .18)
    box(c, -210, -280, 420, 560, "#FFFDF3", 6)
    for i in range(12):
        line(c, [(-196, -226 + i * 42), (196, -226 + i * 42)], "#CFE0EE", 3)
    line(c, [(-164, -276), (-164, 276)], "#F2B8B0", 3)
    u = o["gambar"] * 4
    badan = [(-46 - 82 * sin(i * pi / 14), -84 + i * 14) for i in range(15)] + [(-40 + i * 20, 114) for i in range(5)] + [(46 + 82 * sin(i * pi / 14), 112 - i * 14) for i in range(15)]
    _coret(c, badan, u)
    _coret(c, [(-54, -84), (54, -84), (76, -132), (38, -118), (0, -136), (-38, -118), (-76, -132), (-54, -84)], u - .8)
    _coret(c, [(-24, 6), (-24, -20), (-14, -36), (0, -42), (14, -36), (24, -20), (24, 6)], u - 1.5)
    _coret(c, [(-40, 6), (40, 6), (40, 66), (-40, 66), (-40, 6)], u - 1.9)
    if u > 2.6:
        el(c, 0, 32, 8, 8, "#2B4A9A")
    _coret(c, [(-104, 154), (104, 154), (104, 232), (-104, 232), (-104, 154)], u - 2.4)
    a = cl(u - 3.1)
    if a > 0:
        text(c, "KODE", 0, 213, 58, "#D9432F", a=a)
    if o["jari"]:
        for s in (-1, 1):
            if o["lengan"]:
                line(c, [(s * 262, 330), (s * 330, 640)], o["lengan"], 150)
            line(c, [(s * 250, 210), (s * 262, 300)], o["jari"], 104)
            for i in range(4):
                line(c, [(s * 232, 120 + i * 32), (s * (176 + (i % 3 == 0) * 8), 116 + i * 32)], o["jari"], 32)


def gambar(c, t, o):
    if o["kertas"]:
        return _kertas(c, o)
    tas(c, o["kunci"], o["uang"], o["warna"], o["gelap"], nilai=o["nilai"])
