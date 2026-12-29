from engine.gambar import *

OPSI = dict(bunyi=0, angkat=False, teks="", bentuk="badan", warna="#3A3F4E")


def gagang(c, w):
    """The handset, upright, ear piece on top. 220 long, its middle at the origin."""
    line(c, [(0, -86), (0, 86)], w, 34)
    for q in (-1, 1):
        box(c, -46, q * 88 - 27, 62, 54, w, 20)
        box(c, -52, q * 88 - 20, 14, 40, "#23262F", 6)


def gambar(c, t, o):
    """Desk telephone with a display. Origin: the middle of its foot; 330 x 190. `bentuk: gagang` is only the handset."""
    if o["bentuk"] == "gagang":
        return gagang(c, o["warna"])
    b = o["bunyi"]
    g = b * (3 * sin(o["_t"] * 70)) * (1 if o["_t"] % .8 < .5 else 0)
    c.translate(g, 0)
    box(c, -160, -8, 330, 18, "#000000", 9, .16)
    poly(c, [(-150, -150), (150, -150), (170, 0), (-170, 0)], o["warna"])
    box(c, -36, -138, 176, 62, "#BFE3C8", 8)
    if o["teks"]:
        s = str(o["teks"]).split("\n")
        for i, k in enumerate(s):
            text(c, k, 52, (-98 if len(s) == 1 else -114) + i * 28, min(27, 27 * 160 / lebar_teks(c, k, 27)), "#1D3326")
    for i in range(8):
        box(c, -28 + i % 4 * 42, -64 + i // 4 * 28, 32, 20, "#7B8296", 5)
    if not o["angkat"]:
        c.save()
        c.translate(-98, -104 - 6 * abs(g))
        gagang(c, "#4B5163")
        c.restore()
    else:
        box(c, -124, -140, 50, 118, "#2B2F3B", 14)
    if b > 0:
        for q in (-1, 1):
            for i in range(2):
                c.new_path()
                c.arc(q * (170 + i * 10), -120, 40 + i * 26, (-.6 if q > 0 else pi - .6), (.6 if q > 0 else pi + .6))
                garis(c, "#FFD84D", 10, b * (1 if o["_t"] % .8 < .5 else .25))
