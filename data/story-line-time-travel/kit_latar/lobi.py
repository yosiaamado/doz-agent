import importlib.util
import os

from engine.gambar import *
from engine.rangka import pose_awal, tokoh

OPSI = dict(jam="09.02", tanggal="21 NOV 2025", nama="SANGU", foto=True)


def _laras():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_karakter", "laras.py")
    s = importlib.util.spec_from_file_location("laras_di_lobi", p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m.VARIAN["pendiri"]


def _foto(c):
    box(c, 744, -238, 432, 566, "#000000", 14, .16)
    box(c, 736, -250, 432, 566, "#C98F2B", 12)
    box(c, 752, -234, 400, 534, "#FFF9EC", 4)
    box(c, 770, -216, 364, 498, "#F4C77A")
    c.save()
    c.rectangle(770, -216, 364, 498)
    c.clip()
    el(c, 952, 40, 210, 210, "#F9DDA5")
    C = _laras()
    p = dict(pose_awal(C), mulut="senyum", kaki=False, skala=1.42)
    c.translate(952, 474)
    tokoh(c, C, p)
    c.restore()
    box(c, 770, 338, 364, 104, "#C98F2B", 10)
    box(c, 776, 344, 352, 92, "#FFF3DB", 7)
    text(c, "LARAS", 952, 386, 42, TINTA)
    text(c, "Pendiri Sangu", 952, 422, 32, "#7A4B34")


def _struk(c):
    """An old phone-counter receipt in a small frame. Nobody explains it."""
    box(c, 884, 470, 136, 176, "#7A4B34", 6)
    box(c, 893, 479, 118, 158, "#FFF9EC", 2)
    poly(c, [(918, 490), (986, 487), (989, 625), (980, 618), (971, 626), (962, 619), (953, 627), (944, 620), (935, 628), (921, 622)], "#E9D9B4")
    for i, w in enumerate((44, 30, 40, 26, 36)):
        line(c, [(928, 505 + i * 14), (928 + w, 504 + i * 14)], "#A08E6C", 4)
    rr(c, 934, 578, 34, 26, 5)
    c.set_line_width(4)
    col(c, "#3F5E8C")
    c.stroke()
    line(c, [(972, 596), (980, 604)], "#3F5E8C", 4)


def lapis(o):
    def ruang(c):
        penuh(c, "#CFE3DF")
        box(c, 700, -700, 520, 1580, "#BAD5D0")
        for x in (-440, 1330, 1720):  # tall windows
            box(c, x, -420, 330, 1130, "#FFFFFF", 8)
            box(c, x + 14, -406, 302, 1102, "#9FD2E6", 4)
            for i in range(4):
                box(c, x + 20 + i * 74, 400 - (i * 137 + x) % 260, 66, 700, ("#86B9CD", "#93C5D7")[i % 2])
            box(c, x + 158, -420, 14, 1130, "#FFFFFF")
        box(c, -600, 880, 3200, 1100, "#D9CBB4")
        box(c, -600, 866, 3200, 18, "#A9927A")
        for i in range(-4, 16):
            poly(c, [(i * 220, 884), (i * 220 + 8, 884), (i * 220 - 180, 1980), (i * 220 - 196, 1980)], "#CBBBA1")
        text(c, str(o["nama"]), 330, 160, 128, "#2E8077")
        box(c, 70, 610, 560, 264, "#2E8077", 16)  # reception
        box(c, 50, 590, 600, 36, "#FFF9EC", 14)
        box(c, 110, 660, 480, 12, "#266B64", 6)
        box(c, 470, 510, 110, 78, "#2B3450", 8)
        box(c, 517, 586, 16, 12, "#2B3450")
        box(c, 216, -214, 460, 226, "#2B2E42", 26)  # wall clock
        box(c, 230, -200, 432, 198, "#17141F", 18)
        text(c, str(o["jam"]), 446, -82, 128, "#7CF0C0")
        text(c, str(o["tanggal"]), 446, -26, 40, "#FFF9EC")
        if o["foto"]:
            _foto(c)
            _struk(c)
        for x in (1270,):
            box(c, x - 46, 770, 92, 110, "#FFF9EC", 12)
            for a in range(7):
                b = -pi / 2 + (a - 3) * .36
                line(c, [(x, 780), (x + 150 * cos(b), 780 + 190 * sin(b))], ("#3FA66B", "#2E8453")[a % 2], 26)
        for x in (446, 952):
            glow(c, x, -330, 620, "#FFF3C4", .3)

    return [dict(gambar=ruang)]
