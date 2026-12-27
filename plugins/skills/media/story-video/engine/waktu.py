"""Time anchors and animated values. Pure Python: no drawing library needed.

A cue is a number (seconds from the start of the scene) or text:
  awal, akhir            start and end of the scene
  b2, b2.akhir, b2@45%   start, end, or a point inside spoken line b2 (or any line id)
  +0.4                   0.4 s after the previous key (only inside an animated value)
Any of them takes an offset: b2.akhir+0.15, akhir-0.8.

An animated value is a map from cue to value: {0: 1.0, akhir: 1.16}. Numbers glide
smoothly between keys and hold outside them; everything else switches at the key.
[1.0, memantul] overshoots into the value, [1.0, lurus] moves at constant speed.
"""
import re

LAJU = ("halus", "memantul", "lurus")
_CUE = re.compile(r"^\s*([A-Za-z_]\w*)(?:(\.akhir)|@(\d+(?:\.\d+)?)%)?\s*(?:([+-])\s*(\d+(?:\.\d+)?))?\s*$")
_RELATIF = re.compile(r"^\s*\+\s*(\d+(?:\.\d+)?)\s*$")


class CueSalah(ValueError):
    pass


def detik(cue, garis, durasi, sebelum=None):
    """Seconds for a cue. garis: {id: (start, duration)}."""
    if isinstance(cue, bool) or cue is None:
        raise CueSalah(f"not a cue: {cue!r}")
    if isinstance(cue, (int, float)):
        return float(cue)
    try:
        return float(cue) if not cue.strip().startswith("+") else _setelah(cue, sebelum)
    except ValueError as e:
        if isinstance(e, CueSalah):
            raise
    m = _CUE.match(cue)
    if not m:
        raise CueSalah(f"cannot read cue {cue!r}")
    nama, akhir, persen, tanda, geser = m.groups()
    if nama in ("awal", "akhir"):
        if akhir or persen:
            raise CueSalah(f"cannot read cue {cue!r}")
        t = 0. if nama == "awal" else durasi
    elif nama in garis:
        mulai, lama = garis[nama]
        t = mulai + (lama if akhir else lama * float(persen) / 100 if persen else 0)
    else:
        raise CueSalah(f"cue {cue!r} names line {nama!r}; this scene has {', '.join(garis) or 'no lines'}")
    return t + (float(geser) * (1 if tanda == "+" else -1) if geser else 0)


def _setelah(cue, sebelum):
    m = _RELATIF.match(cue)
    if not m or sebelum is None:
        raise CueSalah(f"relative cue {cue!r} needs an earlier key")
    return sebelum + float(m.group(1))


def _angka(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _bisa_geser(a, b):
    if _angka(a) and _angka(b):
        return True
    return (isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)) and len(a) == len(b)
            and all(_bisa_geser(p, q) for p, q in zip(a, b)))


def _campur(a, b, u):
    return a + (b - a) * u if _angka(a) else [_campur(p, q, u) for p, q in zip(a, b)]


class Lintasan:
    """An animated value with its cues already turned into seconds."""

    def __init__(self, peta, garis, durasi):
        self.kunci, t = [], None
        for cue, v in peta.items():
            baru = detik(cue, garis, durasi, t)
            if t is not None and baru < t - 1e-6:
                raise CueSalah(f"key {cue!r} ({baru:.2f}s) comes before the key above it ({t:.2f}s)")
            t, laju = baru, "halus"
            if isinstance(v, (list, tuple)) and v and v[-1] in LAJU:
                laju = v[-1]
                v = v[0] if len(v) == 2 else list(v[:-1])
            self.kunci.append((t, v, laju))

    def di(self, t):
        k = self.kunci
        if t <= k[0][0]:
            return k[0][1]
        for (ta, a, _), (tb, b, laju) in zip(k, k[1:]):
            if t < tb:
                if not _bisa_geser(a, b):
                    return a
                u = (t - ta) / (tb - ta)
                if laju == "halus":
                    u = u * u * (3 - 2 * u)
                elif laju == "memantul":
                    u = 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2
                return _campur(a, b, u)
        return k[-1][1]


def siapkan(v, garis, durasi):
    """Turns {cue: value} into a Lintasan; anything else is a constant."""
    return Lintasan(v, garis, durasi) if isinstance(v, dict) else v


def nilai(v, t):
    return v.di(t) if isinstance(v, Lintasan) else v
