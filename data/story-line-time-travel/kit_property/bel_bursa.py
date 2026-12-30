from engine.gambar import *

OPSI = dict(bunyi=0, bagian="bel", tekan=0, kaki=420)
EMAS, GELAP, TERANG = "#F0B429", "#C98A1B", "#FFE08A"


def tombol(c, tekan):
    """Pedestal with a red push button. Origin: the floor under it; 300 high, the button's top at -300."""
    el(c, 0, 2, 96, 12, "#000000", .25)
    poly(c, [(-62, -236), (62, -236), (78, 0), (-78, 0)], "#6B4A8A")
    poly(c, [(20, -236), (62, -236), (78, 0), (28, 0)], "#57397A")
    box(c, -88, -10, 176, 14, "#3B2747", 6)
    box(c, -84, -258, 168, 30, "#8A63AE", 10)
    y = -262 + 20 * cl(tekan)
    box(c, -46, y - 18, 92, 40, "#A52C26", 16)
    el(c, 0, y - 18, 46, 20, "#E8443A")
    el(c, -14, y - 24, 16, 6, "#FFFFFF", .5)


def gambar(c, t, o):
    if o["bagian"] == "tombol":
        return tombol(c, o["tekan"])
    a = .2 * o["bunyi"] * sin(o["_t"] * 21)
    for q in (-1, 1):  # frame
        box(c, q * 196 - 15, -20, 30, o["kaki"], "#7A4B34", 8)
        box(c, q * 196 - 48, o["kaki"] - 36, 96, 22, "#5E3828", 8)
    box(c, -226, -44, 452, 36, "#8E5A38", 12)
    c.save()
    c.translate(0, -8)
    c.rotate(a)
    box(c, -13, 0, 26, 40, GELAP, 6)
    c.save()
    c.rotate(-a * 1.9)
    line(c, [(0, 60), (0, 322)], GELAP, 14)
    el(c, 0, 332, 28, 28, GELAP)
    c.restore()

    def badan():
        c.new_path()
        c.move_to(-150, 300)
        c.curve_to(-104, 250, -118, 150, -96, 92)
        c.curve_to(-70, 20, 70, 20, 96, 92)
        c.curve_to(118, 150, 104, 250, 150, 300)
        c.close_path()
    badan()
    col(c, EMAS)
    c.fill()
    c.save()
    badan()
    c.clip()
    poly(c, [(40, 0), (200, 0), (200, 320), (78, 320)], GELAP, .6)
    poly(c, [(-74, 60), (-44, 50), (-66, 260), (-104, 280)], TERANG, .9)
    c.restore()
    box(c, -160, 288, 320, 26, GELAP, 13)
    box(c, -160, 284, 320, 18, TERANG, 9)
    c.restore()
    if o["bunyi"] > 0:
        for q in (-1, 1):
            for i, r in enumerate((236, 276, 316)):
                u = .5 + .5 * sin(o["_t"] * 16 - i)
                line(c, [(q * r * cos(b), 150 - r * sin(b)) for b in (-.3, -.15, 0, .15, .3)], TERANG, 12, o["bunyi"] * u)
