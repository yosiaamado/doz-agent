from engine.gambar import *

OPSI = dict(judul="PEMAKAI TIKTUK", angka="999.998", mati=0, nyala=0, gantung=False)


def gambar(c, t, o):
    """Television on a stand with one number on it. Origin: the floor under its middle; the screen is 720 x 400, its middle 640 up."""
    if o["gantung"]:  # two rods to the ceiling instead of the stand
        for q in (-1, 1):
            box(c, q * 230 - 9, -1500, 18, 660, "#3A3F4E")
    else:
        el(c, 0, 0, 190, 15, "#000000", .16)
        box(c, -22, -450, 44, 446, "#3A3F4E", 8)
        box(c, -150, -20, 300, 22, "#2B2F3B", 10)
    box(c, -386, -866, 772, 452, "#23262F", 26)
    c.save()
    rr(c, -360, -840, 720, 400, 12)
    c.clip()
    box(c, -360, -840, 720, 400, "#7D5A9B")
    for i in range(12):
        a = i * pi / 6 + o["_t"] * .3
        poly(c, [(0, -640), (560 * cos(a), -640 + 560 * sin(a)), (560 * cos(a + .26), -640 + 560 * sin(a + .26))], "#FFFFFF", .08)
    poly(c, [(-318, -794), (-272, -768), (-318, -742)], "#FFD84D")
    text(c, str(o["judul"]), 24, -745, 60, "#FFF9EC")
    k = 1 + .12 * o["nyala"]
    c.save()
    c.translate(0, -580)
    c.scale(k, k)
    text(c, str(o["angka"]), 0, 52, min(150, 150 * 610 / lebar_teks(c, str(o["angka"]) or "0", 150)), "#FFD84D")
    c.restore()
    if o["mati"] > 0:
        box(c, -360, -840, 720, 400, "#0D0C14", 0, o["mati"])
        poly(c, [(-300, -840), (-180, -840), (-330, -440), (-450, -440)], "#FFFFFF", .05 * o["mati"])
    c.restore()
    if o["mati"] < .5:
        o["_catat"]("layar besar", -330, -800, 330, -500)
