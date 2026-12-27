from engine.gambar import *


def sanggul(c):
    el(c, 34, -116, 46, 42, TINTA)
    el(c, 34, -112, 30, 26, "#3A272B")


def rambut(c, belakang):
    if belakang:
        c.new_path()
        c.save()
        c.scale(1.03, 1)
        c.arc(0, -2, 95, 0, 2 * pi)
        c.restore()
        col(c, TINTA)
        c.fill()
        el(c, 0, -60, 50, 46, "#3A272B")
        return
    c.new_path()
    c.move_to(-96, 18)
    c.curve_to(-112, -84, -52, -108, 0, -106)
    c.curve_to(56, -108, 112, -80, 96, 18)
    c.curve_to(92, -26, 70, -50, 18, -66)
    c.curve_to(-8, -40, -70, -36, -96, 18)
    col(c, TINTA)
    c.fill()


def bunga(c, belakang):
    for i in range(6):
        for j in range(13):
            x, y = -105 + i * 42 + (j % 2) * 21, 30 + j * 36
            for a in range(4):
                el(c, x + 7 * cos(a * pi / 2 + .78), y + 7 * sin(a * pi / 2 + .78), 5, 5, "#F6C66A")


_DASAR = dict(kulit="#E3A877", bayang="#C98A5B", baju="#B8405E", baju2="#96304B", celana="#96304B", w=82, kaki=60,
              gaun=True, bulu_mata=True, rambut=rambut, sanggul=sanggul, motif=bunga)
VARIAN = {
    "duduk": dict(_DASAR, T=300),
    "berdiri": dict(_DASAR, T=430),
}
SUARA = {"piper": dict(nada=2, tempo=.94), "gemini": dict(voice="Vindemiatrix")}
