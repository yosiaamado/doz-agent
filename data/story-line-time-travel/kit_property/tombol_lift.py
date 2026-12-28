from engine.gambar import *

OPSI = dict(tekan=0, dinding=False)


def _tombol(c, x, y, nyala):
    el(c, x, y + 2, 21, 21, "#6E5630")
    el(c, x, y, 19, 19, "#FFE08A" if nyala else "#F4EEDF")


def gambar(c, t, o):
    if o["dinding"]:
        box(c, -700, -900, 1400, 1800, "#5B4350")
        box(c, -130, -900, 260, 1800, "#664C59")
    box(c, -56, -150, 112, 300, "#A9803F", 16)
    box(c, -50, -144, 100, 288, "#D9B36A", 12)
    for i, s in enumerate(("19", "10", "5", "1")):
        x, y = (-24, 24)[i % 2], (-108, -58)[i // 2]
        _tombol(c, x, y, s == "1")
        text(c, s, x, y + 6, 17, TINTA)
    line(c, [(-34, -22), (34, -22)], "#A9803F", 3)
    # open <|> above, close >|< below: the one that is held
    for y, tutup in ((8, False), (92, True)):
        n = o["tekan"] if tutup else 0
        if n > .05:
            glow(c, 0, y, 70, "#FF7A5C", .75 * n)
        el(c, 0, y + 3, 27, 27, "#6E5630")
        el(c, 0, y + 2 * n, 25, 25, "#FF7A5C" if n > .05 else "#F4EEDF")
        w = "#FFFFFF" if n > .05 else TINTA
        line(c, [(0, y - 10), (0, y + 10)], w, 3)
        for q in (-1, 1):
            a, b = (15, 5) if tutup else (6, 16)
            poly(c, [(q * a, y - 7), (q * a, y + 7), (q * b, y)], w)
    text(c, "TUTUP", 0, 57, 18, "#5B3F1C")
