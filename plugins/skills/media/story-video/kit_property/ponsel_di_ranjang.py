from engine.gambar import *

OPSI = dict(turun=0, nyala=1, kulit="#E3A877", lengan="#4A567A")


def gambar(c, t, o):
    k, on = o["turun"], o["nyala"]
    if k >= 1:
        return
    px, py = lerp(0, 235, k), lerp(0, 170, k)
    line(c, [(55, 170), (25, 90), (px + 6, py + 48)], o["kulit"], 36)
    line(c, [(65, 180), (35, 115)], o["lengan"], 52)
    if on > 0:
        glow(c, px - 60, py + 60, 430, "#8FC7FF", .5 * on)
    c.save()
    c.translate(px, py)
    c.rotate(.25)
    box(c, -34, -62, 68, 124, "#0E0E18", 12)
    box(c, -28, -54, 56, 108, "#BFE0FF" if on > .5 else "#1C1F33", 6)
    c.restore()
