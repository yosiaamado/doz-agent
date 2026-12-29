import importlib.util
import os

from engine.gambar import *

_s = importlib.util.spec_from_file_location("kit_logo_gerai", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_property", "logo.py"))
_logo = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_logo)

OPSI = dict(waktu="siang", pintu=False, toilet=False, tirai=False, pesta=False, nama="KOPI KENALAN")
KAYU, KAYU2, MEREK = "#8E5836", "#7A4B34", "#8A4B2E"


def papan(c, x, y, w, h, nama):
    """The sign: the logo's cup and the name. `gerai_kopi_luar` uses the same one."""
    box(c, x - w / 2, y + 8, w, h, "#000000", 24, .18)
    box(c, x - w / 2, y, w, h, MEREK, 24)
    box(c, x - w / 2 + 8, y + 8, w - 16, h - 16, "#A35D3B", 18)
    box(c, x - w / 2 + 14, y + 14, w - 28, h - 28, MEREK, 14)
    k = h / 190
    c.save()
    c.translate(x - w / 2 + 78 * k, y + h / 2)
    c.scale(k, k)
    _logo.gambar(c, 0, dict(_logo.OPSI, bentuk="kopi", warna="#FFF9EC", warna2="#E8743B", kartu=False, _catat=lambda *a: None))
    c.restore()
    uk = min(h * .56, h * .56 * (w - 190 * k) / lebar_teks(c, nama, h * .56))
    text(c, nama, x + 56 * k, y + h / 2 + uk * .36, uk, "#FFF9EC")


def _jalan(c, x, y, w, h, malam):
    """What the glass shows: the street outside."""
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    grad(c, 0, y, 0, y + h, [(0, "#101938"), (1, "#3A3F78")] if malam else [(0, "#8FD3EC"), (1, "#FFF0CF")])
    c.paint()
    for i in range(8):
        q = 150 + (i * 97) % 170
        box(c, -60 + i * 128, 640 - q, 112, 600, ("#232C54", "#1B2344")[i % 2] if malam else ("#A9C9D6", "#BFD8E0")[i % 2])
        for j in range(3):
            box(c, -40 + i * 128 + (j % 2) * 44, 664 - q + j * 46, 24, 26, "#F5C35B" if malam else "#E6F2F4", 2, .8)
    box(c, -200, 640, 1400, 70, "#4A4660" if malam else "#C9C2B4")
    box(c, -200, 706, 1400, 300, "#2B2E42" if malam else "#8A8E99")
    c.restore()


def _pintu_kaca(c, buka, malam):
    x, y, w, h = 570, 180, 280, 688
    box(c, x - 20, y - 20, w + 40, h + 20, KAYU2, 6)
    _jalan(c, x, y, w, h, malam)
    if buka:
        if not malam:
            poly(c, [(x, 872), (x + w, 872), (x + w + 130, 1240), (x - 90, 1240)], "#FFF1B8", .4)
        p = [(x, y), (x - 96, y - 26), (x - 96, y + h + 46), (x, y + h)]
        poly(c, p, KAYU)
        poly(c, [(x - 14, y + 34), (x - 82, y + 16), (x - 82, y + h - 60), (x - 14, y + h - 80)], "#CDEBEA", .85)
        box(c, x - 80, y + 330, 12, 90, "#F0B429", 6)
        return
    for a, b, p, q in ((x, y, 26, h), (x + w - 26, y, 26, h), (x, y, w, 26), (x, y + h - 110, w, 110)):
        box(c, a, b, p, q, KAYU)
    poly(c, [(x + 40, y + 380), (x + 40, y + 260), (x + 190, y + 40), (x + 244, y + 40)], "#FFFFFF", .22)
    box(c, x + w - 50, y + 320, 14, 110, "#F0B429", 7)


def _pintu_toilet(c, buka):
    x, y, w, h = 1790, 180, 220, 688
    box(c, x - 20, y - 20, w + 40, h + 20, KAYU2, 6)
    box(c, x - 6, y - 100, w + 12, 66, "#2F8078", 12)
    text(c, "TOILET", x + w / 2, y - 53, 44, "#FFF9EC")
    if not buka:
        box(c, x, y, w, h, "#A9714A", 4)
        for i in (0, 1):
            box(c, x + 28, y + 40 + i * 330, w - 56, 270, KAYU, 6)
        el(c, x + 26, y + 352, 12, 15, "#F0B429")
        return
    box(c, x, y, w, h, "#BFDDE2")
    for i in range(1, 9):
        line(c, [(x, y + i * 80), (x + w, y + i * 80)], "#9CC4CC", 4)
    for i in range(1, 4):
        line(c, [(x + i * 56, y), (x + i * 56, y + h)], "#9CC4CC", 4)
    box(c, x + 70, y + 420, 92, 110, "#FFFFFF", 16)  # cistern and bowl
    box(c, x + 56, y + 530, 120, 34, "#F4EEDF", 14)
    poly(c, [(x + 66, y + 560), (x + 166, y + 560), (x + 146, y + 680), (x + 86, y + 680)], "#FFFFFF")
    poly(c, [(x + w, y), (x + w + 82, y - 24), (x + w + 82, y + h + 44), (x + w, y + h)], "#A9714A")
    el(c, x + w + 66, y + 352, 9, 13, "#F0B429")


def lapis(o):
    malam = o["waktu"] == "malam"

    def ruang(c):
        penuh(c, "#F6E3C5")
        box(c, -600, -700, 3200, 560, "#7A4B34")  # dark ceiling with beams
        for i in range(-3, 17):
            box(c, i * 170, -700, 14, 560, "#6A3F2B")
        box(c, -600, -146, 3200, 14, "#5A3525")
        box(c, -600, 620, 3200, 250, "#D9A679")
        box(c, -600, 612, 3200, 14, "#B9774A")
        for i in range(-6, 28):
            box(c, i * 96, 630, 5, 236, "#B9774A", 0, .4)
        box(c, -600, 868, 3200, 1100, "#B9B3A6")
        for i in range(-6, 24):
            line(c, [(960 + (i * 170 - 960) * .8, 884), (i * 170 + (i * 170 - 960) * .7, 1900)], "#A29B8D", 5)
        for y in (884, 950, 1050, 1190, 1380):
            line(c, [(-600, y), (2600, y)], "#A29B8D", 5)
        box(c, -600, 856, 3200, 20, KAYU2)
        # the window to the street
        box(c, 22, 172, 496, 546, KAYU2, 8)
        _jalan(c, 40, 190, 460, 510, malam)
        poly(c, [(90, 700), (90, 560), (300, 190), (390, 190)], "#FFFFFF", .16)
        box(c, 6, 700, 528, 30, KAYU, 8)
        _pintu_kaca(c, o["pintu"], malam)
        # tiles, shelves and menu behind the counter
        box(c, 1030, 232, 676, 636, "#EFD3A8")
        for i in range(8):
            for j in range(9):
                box(c, 1036 + j * 75, 238 + i * 50, 68, 43, "#F9EDD6" if (i + j) % 5 else "#EBC58F", 5)
        for x in (1040, 1566):
            for y in (330, 460):
                box(c, x, y, 130, 14, KAYU2, 4)
                for i in range(3):
                    poly(c, [(x + 10 + i * 40, y - 46), (x + 42 + i * 40, y - 46), (x + 38 + i * 40, y), (x + 14 + i * 40, y)],
                         ("#FFFFFF", "#E8743B", "#FFF3DB")[(i + y // 100) % 3])
        if o["tirai"]:  # 2025: the kitchen is behind a curtain, nobody sees how it is made
            box(c, 1206, 236, 330, 18, "#F0B429", 8)
            for i in range(8):
                h = ("#C4515A", "#A93F4B")[i % 2]
                box(c, 1210 + i * 40, 250, 42, 620, h, 12)
            text(c, "DAPUR", 1371, 330, 52, "#FFF3DB")
        for x in (1190, 1560):  # lamps
            line(c, [(x, -140), (x, 0)], "#3A3F4E", 5)
        papan(c, 1365, 12, 700, 176, str(o["nama"]))
        _pintu_toilet(c, o["toilet"])
        # a plant in the corner by the door
        for i in range(7):
            a = pi + i * pi / 6
            line(c, [(936, 720), (936 + 40 * cos(a), 640 + 50 * sin(a)), (936 + 66 * cos(a), 670 + 80 * sin(a))], ("#3E8E57", "#57A96C")[i % 2], 18)
        poly(c, [(894, 720), (978, 720), (966, 868), (906, 868)], "#E8743B")
        if o["pesta"]:  # opening day: a string of flags
            c.new_path()
            c.move_to(-60, 20)
            c.curve_to(260, 130, 560, 130, 990, -20)
            garis(c, "#FFF9EC", 6)
            for i in range(11):
                u = (i + .5) / 11
                x = (1 - u) ** 3 * -60 + 3 * u * (1 - u) ** 2 * 260 + 3 * u * u * (1 - u) * 560 + u ** 3 * 990
                y = (1 - u) ** 3 * 20 + 3 * u * (1 - u) ** 2 * 130 + 3 * u * u * (1 - u) * 130 + u ** 3 * -20
                poly(c, [(x - 30, y), (x + 30, y), (x, y + 62)], ("#D9432F", "#F0B429", "#2F8078", "#6FA8D8")[i % 4])
        if malam:
            c.rectangle(-600, -700, 3200, 2600)
            col(c, "#1B1E3C", .5)
            c.fill()
            glow(c, 1300, 470, 900, "#FFD08A", .52)

    def meja(c):
        """The counter. Its top edge is y 800, x 1010-1730."""
        el(c, 1370, 1152, 430, 22, "#000000", .14)
        # coffee machine at the right end
        box(c, 1530, 618, 176, 182, "#C9CED8", 16)
        box(c, 1530, 618, 176, 46, "#8A92A3", 16)
        box(c, 1552, 690, 132, 84, "#5A6072", 8)
        for x in (1584, 1650):
            box(c, x - 14, 690, 28, 22, "#2B2B36", 5)
            box(c, x - 4, 712, 8, 14, "#2B2B36")
        el(c, 1560, 640, 8, 8, "#3FA66B")
        box(c, 1010, 800, 720, 38, "#6E4630", 10)
        box(c, 1028, 838, 684, 312, "#A9683E")
        for i in range(9):
            box(c, 1040 + i * 75, 850, 66, 290, "#B9774A", 6)
        box(c, 1028, 838, 684, 12, "#000000", 0, .14)
        el(c, 1370, 994, 86, 86, "#FFF3DB")
        c.save()
        c.translate(1370, 994)
        c.scale(.86, .86)
        _logo.gambar(c, 0, dict(_logo.OPSI, bentuk="kopi", warna=MEREK, warna2="#E8743B", kartu=False, _catat=lambda *a: None))
        c.restore()
        if malam:
            box(c, 1010, 800, 720, 352, "#1B1E3C", 10, .22)

    return [dict(gambar=ruang), dict(gambar=meja)]
