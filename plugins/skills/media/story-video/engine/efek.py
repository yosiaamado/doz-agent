"""Sound effects, synthesised. Each function returns mono samples at SR.

`lama` is the length in seconds for the ones that fill a stretch (jangkrik, masak).
"""
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100


def pita(x, a, b):
    return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)


def _t(lama):
    return np.arange(int(lama * SR)) / SR


def pop(rng, lama=None, nada=420):
    q = _t(.12)
    return np.sin(2 * np.pi * (nada * q + nada * 3 * q * q)) * np.exp(-q * 32)


def whoosh(rng, lama=None):
    q = np.linspace(0, 1, int((lama or .5) * SR))
    return pita(rng.normal(size=len(q)), 400, 2600) * np.sin(np.pi * q) ** 2


def detak(rng, lama=None):
    q = _t(.03)
    return pita(rng.normal(size=len(q)), 1500, 6000) * np.exp(-q * 160)


def lembar_kalender(rng, lama=None, jumlah=18):
    """Pages flipping, slowing down."""
    hasil = np.zeros(int(1.5 * SR))
    for i in range(int(jumlah)):
        a, x = int(1.35 * (i / jumlah) ** .8 * SR), detak(rng)
        hasil[a:a + len(x)] += x
    return hasil


def kertas_geser(rng, lama=None):
    """Folded paper sliding inside a small hard case, then a soft tap when it stops."""
    q = np.linspace(0, 1, int((lama or .28) * SR))
    kasar = np.interp(q, np.linspace(0, 1, 26), rng.random(26)) ** 2
    geser = pita(rng.normal(size=len(q)), 1800, 7000) * kasar * np.sin(np.pi * q ** .6)
    k = _t(.06)
    ketuk = (pita(rng.normal(size=len(k)), 250, 1100) + .5 * np.sin(2 * np.pi * 310 * k)) * np.exp(-k * 90)
    return np.concatenate([geser, ketuk])


def ting(rng, lama=None):
    """Lift arriving: one clear bell."""
    q = _t(1.2)
    return sum(a * np.sin(2 * np.pi * f * q) * np.exp(-q * r) for f, a, r in ((1318, .6, 4), (2637, .25, 7), (3955, .1, 11))) * np.minimum(1, q * 400)


def jago(rng, lama=None):
    q = _t(1.7)
    f = np.interp(q, [0, .12, .2, .22, .4, .45, .6, 1.2, 1.7], [420, 620, 600, 560, 720, 700, 900, 860, 480])
    a = np.interp(q, [0, .03, .16, .2, .24, .36, .42, .5, 1.2, 1.7], [0, 1, 1, .05, 1, 1, .1, 1, .9, 0])
    ph = 2 * np.pi * np.cumsum(f * (1 + .012 * np.sin(2 * np.pi * 28 * q))) / SR
    return pita(sum(np.sin(h * ph) / h ** .7 for h in range(1, 9)), 700, 3400) * a


def jangkrik(rng, lama=1.):
    q = _t(lama)
    return (np.sin(2 * np.pi * 4300 * q) * (np.sin(2 * np.pi * 22 * q) > 0) * ((q % 1.1) < .42)
            * np.minimum(1, lama - q))


def masak(rng, lama=1.):
    """Sizzling pan."""
    q = _t(lama)
    titik = np.arange(0, lama + .05, .05)
    return (pita(rng.normal(size=len(q)), 2500, 9000) * (.6 + .4 * np.interp(q, titik, rng.random(len(titik))))
            * np.minimum(1, q * 3))


# name: (function, default loudness, fills the stretch between mulai and sampai)
EFEK = {"pop": (pop, .35, False), "whoosh": (whoosh, .16, False), "detak": (detak, .5, False),
        "lembar_kalender": (lembar_kalender, .5, False), "jago": (jago, .1, False),
        "kertas_geser": (kertas_geser, .5, False), "ting": (ting, .25, False),
        "jangkrik": (jangkrik, .012, True), "masak": (masak, .035, True)}
OPSI = {"pop": {"nada"}, "lembar_kalender": {"jumlah"}}
