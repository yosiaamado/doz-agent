from engine.gambar import *


def rambut(c, belakang):
    if belakang:
        c.new_path()
        c.save()
        c.scale(1.03, 1)
        c.arc(0, -2, 95, 0, 2 * pi)
        c.restore()
        col(c, TINTA)
        c.fill()
    for i in range(11):
        a = pi + pi * i / 10
        el(c, 88 * cos(a), -18 + 84 * sin(a), 30, 30, TINTA)
    if belakang:
        return
    c.new_path()
    c.arc(0, -14, 90, pi, 2 * pi)
    c.curve_to(60, -52, -60, -52, -90, -14)
    col(c, TINTA)
    c.fill()
    for i in range(6):
        el(c, -62 + i * 25, -58, 20, 18, TINTA)


def garis_garis(c, belakang):
    for i in range(3):
        box(c, -120, 52 + i * 44, 240, 15, "#F4E6B8")


VARIAN = {
    "anak": dict(kulit="#A9714A", bayang="#8E5A38", baju="#3FA66B", baju2="#2E8453", celana="#7A4B34",
                 T=165, w=64, kaki=125, rambut=rambut, motif=garis_garis),
}
SUARA = {"piper": dict(nada=2.5, tempo=1.12), "gemini": dict(voice="Fenrir")}
