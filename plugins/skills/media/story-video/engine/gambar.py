"""Drawing primitives. Every kit file draws with these: `from engine.gambar import *`.

World coordinates are 1920x1080 whatever the output format is. `c` is a cairo context,
colours are '#RRGGBB'.
"""
import math
import random
from math import cos, pi, sin

from engine.pustaka_cairo import FONT, cr

TINTA = "#2A1B1E"  # near-black used for hair, brows and mouths
KERTAS = "#FFF9EC"
INF = 1e9


def hx(h, a=1):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def cl(x, a=0, b=1):
    return max(a, min(b, x))


def lerp(a, b, u):
    return a + (b - a) * u


def ease(t, a, b):
    """0 before a, 1 after b, smooth in between."""
    u = cl((t - a) / max(1e-6, b - a))
    return u * u * (3 - 2 * u)


def back(t, a, d=.4):
    """Like ease over d seconds, but overshoots and settles: for things that pop in."""
    u = cl((t - a) / d)
    return 0 if u <= 0 else 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2


def col(c, h, a=1):
    c.set_source_rgba(*hx(h, a))


def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, pi / 2)
    c.arc(x + r, y + h - r, r, pi / 2, pi)
    c.arc(x + r, y + r, r, pi, 1.5 * pi)
    c.close_path()


def box(c, x, y, w, h, warna, r=0, a=1):
    col(c, warna, a)
    rr(c, x, y, w, h, r) if r else c.rectangle(x, y, w, h)
    c.fill()


def el(c, x, y, a, b, warna, al=1):
    if a <= 0 or b <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(a, b)
    c.new_path()
    c.arc(0, 0, 1, 0, 2 * pi)
    c.restore()
    col(c, warna, al)
    c.fill()


def poly(c, p, warna, a=1):
    c.new_path()
    for q in p:
        c.line_to(*q)
    c.close_path()
    col(c, warna, a)
    c.fill()


def line(c, p, warna, w, a=1):
    c.new_path()
    for q in p:
        c.line_to(*q)
    c.set_line_cap(cr.LINE_CAP_ROUND)
    c.set_line_join(cr.LINE_JOIN_ROUND)
    c.set_line_width(w)
    col(c, warna, a)
    c.stroke()


def garis(c, warna, w, a=1):
    """Strokes the current path with round caps."""
    c.set_line_cap(cr.LINE_CAP_ROUND)
    c.set_line_width(w)
    col(c, warna, a)
    c.stroke()


def grad(c, x0, y0, x1, y1, stops):
    """Sets a linear gradient as source. stops: [(0..1, '#hex' or ('#hex', alpha)), ...]"""
    g = cr.LinearGradient(x0, y0, x1, y1)
    for o, h in stops:
        g.add_color_stop_rgba(o, *(hx(*h) if isinstance(h, tuple) else hx(h)))
    c.set_source(g)


def penuh(c, warna=None):
    """Covers everything a camera can see in 16:9 and 9:16. Without a colour, fills with
    the source set by grad()."""
    if warna:
        col(c, warna)
    c.rectangle(-600, -700, 3200, 2600)
    c.fill()


def glow(c, x, y, r, warna, a):
    g = cr.RadialGradient(x, y, 0, x, y, r)
    for o, k in ((0, 1), (.5, .35), (1, 0)):
        g.add_color_stop_rgba(o, *hx(warna, a * k))
    c.set_source(g)
    c.rectangle(x - r, y - r, 2 * r, 2 * r)
    c.fill()


def font(c, ukuran, tebal=True):
    c.select_font_face(FONT, cr.FONT_SLANT_NORMAL,
                       cr.FONT_WEIGHT_BOLD if tebal else cr.FONT_WEIGHT_NORMAL)
    c.set_font_size(ukuran)


def lebar_teks(c, s, ukuran):
    font(c, ukuran)
    return c.text_extents(s)[4]


def text(c, s, x, y, ukuran, warna, rata="c", tepi=None, a=1, tebal_tepi=10):
    w = lebar_teks(c, s, ukuran)
    X = x - (w / 2 if rata == "c" else 0)
    if tepi:
        c.move_to(X, y)
        c.text_path(s)
        c.set_line_join(cr.LINE_JOIN_ROUND)
        c.set_line_width(tebal_tepi)
        col(c, tepi, a)
        c.stroke()
    c.new_path()
    c.move_to(X, y)
    col(c, warna, a)
    c.show_text(s)
    c.new_path()
    return w


def awan(c, x, y, k, n, langkah=52, naik=24, rx=52, ry=34, warna="#FFFFFF", a=.9):
    """A flat cloud: n overlapping ellipses, the middle ones raised."""
    for i in range(n):
        el(c, x + i * langkah * k, y - (0 < i < n - 1) * naik * k, rx * k, ry * k, warna, a)


def bintang(c, x, y, r, warna):
    """Five-pointed star."""
    p = []
    for i in range(10):
        q = r if i % 2 == 0 else r * .45
        p.append((x + q * sin(i * pi / 5), y - q * cos(i * pi / 5)))
    poly(c, p, warna)
