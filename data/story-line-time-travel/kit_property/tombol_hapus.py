from engine.gambar import *

OPSI = dict(teks="HAPUS", tekan=0, warna="#D9432F", gelap="#A8322C", lebar=300)


def gambar(c, t, o):
    """A button on a screen; `tekan` pushes it in. Origin: its middle."""
    w, d = o["lebar"], 12 * o["tekan"]
    box(c, -w / 2, -40 + 14, w, 88, o["gelap"], 24)
    box(c, -w / 2, -40 + d, w, 80, o["warna"], 24)
    text(c, str(o["teks"]), 0, 20 + d, min(56, 56 * (w - 40) / lebar_teks(c, str(o["teks"]), 56)), "#FFF9EC")
