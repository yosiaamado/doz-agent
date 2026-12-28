"""Background music, synthesised: nothing to license, and different for every video.

`gaya` sets chords, tempo and figure; `tempo` and `geser` (semitones) vary it further.
"""
import numpy as np

from engine.efek import SR

GAYA = {
    "hangat": dict(tempo=78, pola=[1, 3, 2, 4, 3, 2, 1, 3], cerah=1.2,
                   akor=[[41, 60, 64, 67, 69], [40, 59, 62, 67, 71], [38, 57, 60, 65, 69], [43, 59, 62, 65, 69]]),
    "ceria": dict(tempo=104, pola=[1, 2, 3, 4, 2, 3, 4, 3], cerah=1.6,
                  akor=[[36, 60, 64, 67, 72], [43, 59, 62, 67, 71], [45, 60, 64, 69, 72], [41, 60, 65, 69, 72]]),
    "tegang": dict(tempo=92, pola=[1, 1, 2, 1, 1, 3, 1, 2], cerah=.8,
                   akor=[[33, 57, 60, 64, 65], [33, 57, 60, 64, 69], [41, 57, 60, 65, 68], [40, 56, 59, 62, 68]]),
    "sendu": dict(tempo=64, pola=[1, 2, 4, 3, 2, 3, 2, 1], cerah=.7,
                  akor=[[45, 60, 64, 67, 71], [41, 57, 60, 64, 72], [48, 60, 64, 67, 71], [43, 59, 62, 67, 69]]),
}
SUASANA = ("normal", "pelan", "pembuka", "mati")  # per scene


def _hz(n):
    return 440 * 2 ** ((n - 69) / 12)


def _piano(f, lama, cerah):
    t = np.arange(int(lama * SR)) / SR
    return ((np.sin(2 * np.pi * f * t + cerah * np.exp(-t * 5) * np.sin(2 * np.pi * f * 2 * t)) * np.exp(-t * 1.3)
             + .15 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 7))
            * np.minimum(1, t / .006) * np.minimum(1, (lama - t) / .1))


def buat(total, bagian, gaya="hangat", tempo=None, geser=0):
    """total: seconds. bagian: [(start of scene, suasana)]. Returns mono samples."""
    g = GAYA[gaya]
    ketuk = 60 / (tempo or g["tempo"])
    bar, akor = 4 * ketuk, [[n + geser for n in a] for a in g["akor"]]
    mus = np.zeros(int((total + 6) * SR))

    def tambah(at, x, k):
        i = max(0, int(at * SR))
        x = x[:len(mus) - i]
        mus[i:i + len(x)] += x * k

    def suasana(t):
        return [s for a, s in bagian if a <= t + 1e-3][-1]

    mulai = next((a for a, s in bagian if s != "pembuka"), total)  # the beat starts when the opening ends
    for k in range(int(mulai / bar) + 1 if mulai > 0 else 0):
        for n in akor[2 if k % 2 else 0]:
            tambah(k * bar, _piano(_hz(n), bar + 1, .3), .05)
    t, k = mulai, 0
    while t < total - 1.5:
        s, a = suasana(t), akor[k % 4]
        if s != "mati":
            tambah(t, _piano(_hz(a[0]), bar + .4, .5), .14 * (.35 if s == "pelan" else 1))
            for j, n in enumerate(a[1:]):
                tambah(t + j * .02, _piano(_hz(n), bar + .6, .6), .055)
            if s == "normal":
                for j, p in enumerate(g["pola"]):
                    if t + j * ketuk / 2 < total - 2:
                        tambah(t + j * ketuk / 2, _piano(_hz(a[p] + 12), 1.4, g["cerah"]), .045 * (.8 if j % 2 else 1.2))
        t, k = t + bar, k + 1
    for n in akor[0] if suasana(total) != "mati" else ():  # a silent last scene stays silent
        tambah(total - 1.9, _piano(_hz(n + (12 if n < 50 else 0)), 4, .6), .07)
    d, gema = int(.31 * SR), mus.copy()
    gema[d:] += .25 * mus[:-d]
    gema[2 * d:] += .12 * mus[:-2 * d]
    return gema
