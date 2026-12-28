from engine.gambar import *

OPSI = dict(tanggal="21 NOV 2025", jam="09.20", gulir=False, nyala=0, warna="#FFF9EC", tepi="#14121C", alas=0)


def _angka_gulir(c, x, y, uk, t, warna, tepi):
    """Two digits spinning backwards too fast to read; the century stays."""
    w = lebar_teks(c, "0", uk)
    text(c, "20", x, y, uk, warna, rata="l", tepi=tepi, tebal_tepi=12)
    x += lebar_teks(c, "20", uk) + 4
    for i, laju in ((0, 9.), (1, 23.)):
        c.save()
        rr(c, x + i * (w + 3) - 2, y - uk * .84, w + 4, uk * .98, 8)
        c.clip()
        col(c, tepi, .75)
        c.paint()
        for j in range(5):
            n = t * laju + j * 2.63
            v = (n % 1 - .5) * uk * 1.5
            text(c, str(int(9 - n % 10)), x + i * (w + 3), y + v, uk, warna, rata="l", a=.34)
        c.restore()


def gambar(c, t, o):
    if not o["tanggal"]:
        return
    sf = c.get_target()
    k = min(sf.get_width(), sf.get_height()) / 1080
    c.identity_matrix()
    c.scale(k, k)
    n = o["nyala"]
    warna, uk = "#FFD84D" if n > .5 else o["warna"], 60
    c.save()
    c.translate(48, 176)
    c.scale(1 + .22 * n, 1 + .22 * n)
    if o["alas"]:  # a dark plate, for a wall with letters on it
        lebar = max(lebar_teks(c, str(o["tanggal"]), uk), lebar_teks(c, str(o["jam"]), 54))
        box(c, -20, -62, lebar + 40, 146 if o["jam"] else 82, o["tepi"], 20, o["alas"])
    if o["gulir"]:
        hari = str(o["tanggal"]).rsplit(" ", 1)[0] + " "
        text(c, hari, 0, 0, uk, warna, rata="l", tepi=o["tepi"], tebal_tepi=12)
        _angka_gulir(c, lebar_teks(c, hari, uk), 0, uk, o["_t"], warna, o["tepi"])
        w = lebar_teks(c, hari + "2000", uk)
    else:
        w = text(c, str(o["tanggal"]), 0, 0, uk, warna, rata="l", tepi=o["tepi"], tebal_tepi=12)
    if o["jam"]:
        text(c, str(o["jam"]), 0, 66, 54, "#FFD84D", rata="l", tepi=o["tepi"], tebal_tepi=12)
    o["_catat"]("pojok", 0, -50, w, 70 if o["jam"] else 10)
    c.restore()
