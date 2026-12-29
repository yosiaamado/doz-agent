from engine.gambar import *

OPSI = dict(pose="ulur", kulit="#D99A68", bayang="#BC7D4E", lengan="", manset="", arah="kiri",
            bahu=None, kulit2="#A9714A", bayang2="#8E5A38", tekuk=0, tali=False, lebar_lengan=0, condong=0, dalam=False, plester=False, jumlah=2)


def _jari(c, titik, w, warna, bayang):
    line(c, titik, bayang, w + 4)
    line(c, titik, warna, w)


def _lengan(c, o, a, b, w):
    """Sleeve from b (far away) to a (the wrist)."""
    if o["lengan"]:
        line(c, [a, b], o["lengan"], w)
        if o["manset"]:
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
            p = (a[0] - ux * w * .28, a[1] - uy * w * .28)
            c.set_line_cap(cr.LINE_CAP_BUTT)
            for k0, k1, h, tebal in ((.0, .34, o["manset"], .98), (.34, .52, o["lengan"], 1.06)):
                c.new_path()
                c.move_to(p[0] + ux * w * k0, p[1] + uy * w * k0)
                c.line_to(p[0] + ux * w * k1, p[1] + uy * w * k1)
                c.set_line_width(w * tebal)
                col(c, h)
                c.stroke()


def _lengan_rapi(c, o, a, b, w):
    """Sleeve with a flat cuff at a, drawn over the forearm, running to b outside the frame."""
    d = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    c.save()
    c.translate(*a)
    c.rotate(math.atan2(uy, ux))
    box(c, w * .12, -w / 2, d, w, o["lengan"], w * .08)
    box(c, w * .3, w * .24, d, w * .26, "#000000", 0, .14)
    box(c, 0, -w * .54, w * .3, w * 1.08, o["manset"] or o["lengan"], w * .09)
    c.restore()


def ulur(c, o):
    """Open hand offered for a handshake: thumb up, fingers forward. Wrist at the origin."""
    k, b = o["kulit"], o["bayang"]
    _lengan(c, o, (24, 0), (320, 0), 66)
    line(c, [(-6, -2), (-46, 0)], k, 62)
    for y0, y1, x in ((24, 27, -112), (11, 12, -130), (-3, -4, -136), (-18, -20, -126)):
        line(c, [(-52, y0), (x, y1)], b, 19)
        line(c, [(-52, y0), (x, y1 - 1)], k, 15.5)
    line(c, [(-14, -4), (-44, 0)], k, 58)
    _jari(c, [(-22, -24), (-52, -50), (-76, -64)], 18, k, b)
    line(c, [(-14, -10), (-34, -22)], k, 26)
    c.new_path()
    c.arc(-30, 8, 18, pi * .9, pi * 1.5)
    garis(c, b, 3.5)


def telapak(c, o):
    """Palm and forearm behind a held object."""
    if not o["bahu"]:  # with `bahu` the arm is a separate item, pose `lengan_dekat`
        if o["lebar_lengan"] and o["lengan"]:
            line(c, [(-14, 60), (-34, 260)], o["kulit"], 104)
            _lengan_rapi(c, o, (-26, 176), (-120, 1100), o["lebar_lengan"])
        else:
            _lengan(c, o, (-26, 205), (-80, 620), 128)
            line(c, [(-14, 60), (-22, 170)], o["kulit"], 104)
    el(c, 0, 40, 112, 104, o["kulit"])


def jari(c, o):
    """Fingertips and thumb in front of the object, drawn after it."""
    k, b = o["kulit"], o["bayang"]
    for i, (y0, y1, x) in enumerate(((-12, -8, 72), (25, 24, 64), (61, 54, 64), (93, 82, 72))):
        _jari(c, [(124 - 6 * (i == 3) * 2, y0), (x, y1)], 31, k, b)
        el(c, x - 3, y1, 7, 9, "#F0BE92")
    _jari(c, [(-104, 96), (-116, 44), (-84, -4)], 38, k, b)
    el(c, -80, -8, 10, 12, "#F0BE92")


def jempol(c, o):
    """Fist with the thumb pressing: the thumb's tip is at the origin, the arm comes from the lower right."""
    k, b = o["kulit"], o["bayang"]
    _lengan(c, o, (176, 226), (560, 640), 168)
    line(c, [(120, 130), (168, 190)], k, 132)
    for i in range(4):
        x, y = 62 + i * 15, 104 + i * 36
        _jari(c, [(x + 66, y - 20), (x, y)], 38, k, b)
    line(c, [(150, 108), (160, 176)], k, 100)
    _jari(c, [(150, 88), (76, 42), (12, 10)], 46, k, b)
    line(c, [(160, 96), (120, 72)], k, 50)
    el(c, 6, 4, 15, 13, "#F0BE92")


def pergelangan(c, o):
    """A forearm lying across the frame with a strap round the wrist; `arloji` with `tali: tidak` goes on top."""
    k, b = o["kulit"], o["bayang"]
    line(c, [(-260, 0), (230, 0)], k, 178)
    box(c, -260, 48, 490, 41, b, 20, .45)
    if o["lengan"]:
        box(c, -1100, -118, 860, 236, o["lengan"], 26)
        box(c, -272, -124, 74, 248, o["manset"] or o["lengan"], 18)
    el(c, 300, 0, 128, 104, k)
    for i, (y, x) in enumerate(((-66, 520), (-24, 552), (18, 540), (58, 500))):
        _jari(c, [(340, y), (x, y + 16)], 42, k, b)
    line(c, [(300, -20), (380, 0)], k, 130)
    _jari(c, [(262, -72), (350, -128), (430, -122)], 46, k, b)
    line(c, [(250, -50), (300, -76)], k, 56)
    box(c, -58, -96, 116, 192, "#7A4B34", 10)
    box(c, -58, 60, 116, 36, "#5A3525", 10)


def lengan_dekat(c, o):
    """The character's own arm reaching towards the viewer: thin at the shoulder (`bahu`), thick at the wrist."""
    bx, by = o["bahu"]
    p = ((bx, by), (bx + 150, by + 60), (232, 200), (20, 88))
    for i in range(81):
        u = i / 80
        a, b, d, e = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        x, y = (sum(k * q[j] for k, q in zip((a, b, d, e), p)) for j in (0, 1))
        r = lerp(24, 46, u)
        if u < .74:
            el(c, x, y, r, r, o["lengan"] or o["kulit"])
        else:
            el(c, x, y, r * .86, r * .86, o["kulit"])


def jabat(c, o):
    """Two clasped hands: `kulit` comes from the left, `kulit2` from the right."""
    k, b, k2, b2 = o["kulit"], o["bayang"], o["kulit2"], o["bayang2"]
    line(c, [(120, 0), (20, 0)], k2, 66)
    line(c, [(70, -2), (24, 2)], k2, 84)
    line(c, [(-120, 0), (-60, 0)], k, 62)
    line(c, [(-62, 0), (6, 4)], b, 86)
    line(c, [(-62, -1), (4, 2)], k, 81)
    for i in range(4):  # the other one's fingers come round from below
        _jari(c, [(10 - i * 19, 48 - i * 2), (-12 - i * 19, 16 + i)], 19, k2, b2)
    _jari(c, [(52, -34), (18, -52), (-14, -48)], 21, k2, b2)
    _jari(c, [(-34, -30), (6, -42), (46, -24)], 23, k, b)
    line(c, [(-44, -20), (-22, -30)], k, 26)


def punggung(c, o):
    """Our own hand from behind, fingers up, the arm coming from below: left hand, thumb on the right."""
    k, b, q = o["kulit"], o["bayang"], o["tekuk"]
    line(c, [(0, 20), (-6, 420)], k, 118)
    line(c, [(44, 30), (40, 420)], b, 26, .45)
    if o["lengan"]:
        _lengan_rapi(c, o, (-4, 175), (-40, 1700), o["lebar_lengan"] or 178)
    _jari(c, [(52, -52), (106, -112), (lerp(140, 74, q), lerp(-196, -128, q))], 47, k, b)  # thumb
    c.new_path()  # back of the hand
    c.move_to(-58, 30)
    c.curve_to(-64, -40, -104, -90, -100, -196)
    c.curve_to(-60, -236, 56, -240, 92, -200)
    c.curve_to(96, -120, 62, -50, 58, 30)
    c.close_path()
    col(c, k)
    c.fill()
    for x, xt, yt in ((-76, -112, -322), (-26, -44, -384), (26, 22, -400), (72, 82, -362)):
        y = -196 - 8 * (abs(x) < 50)
        xt, yt = lerp(xt, x * .98, q), lerp(yt, y - 12, q)
        _jari(c, [(x, y), (xt, yt)], 44, k, b)
        if q < .4 and not o["dalam"]:
            box(c, xt - 11, yt - 13, 22, 24, "#F0BE92", 10)
    line(c, [(-72, -178), (70, -178)], k, 52)
    if o["dalam"]:  # the palm: no nails, no knuckles, three lines
        for p in (((-84, -150), (-30, -120), (70, -168)), ((-86, -108), (-20, -110), (40, -66)), ((84, -150), (20, -120), (24, -10))):
            c.new_path()
            c.move_to(*p[0])
            c.curve_to(*p[1], *p[1], *p[2])
            garis(c, b, 6, .75)
    else:
        for x in (-74, -25, 25, 70):  # knuckles
            c.new_path()
            c.arc(x, -186, 13, pi * 1.15, pi * 1.85)
            garis(c, b, 5, .8)
    if o["tali"]:
        box(c, -66, -36, 132, 78, "#7A4B34", 12)
        box(c, -66, 26, 132, 16, "#5A3525", 6)


def cubit(c, o):
    """Our right hand pinching something small at the origin; the arm comes from the lower right."""
    k, b = o["kulit"], o["bayang"]
    line(c, [(215, 200), (420, 470)], k, 116)
    if o["lengan"]:
        _lengan_rapi(c, o, (330, 350), (1130, 1390), o["lebar_lengan"] or 178)
    line(c, [(150, 150), (222, 206)], k, 150)
    for i, (x, y) in enumerate(((142, 196), (118, 158), (100, 118))):  # folded fingers, the little one lowest
        _jari(c, [(x + 96, y + 6), (x, y)], 40, k, b)
    _jari(c, [(120, 118), (52, 82), (4, 21)], 44, k, b)  # thumb below
    _jari(c, [(206, 92), (124, 8), (8, -24)], 43, k, b)  # index above
    line(c, [(196, 120), (206, 96)], k, 62)
    box(c, 0, -40, 26, 18, "#F0BE92", 8)


def salam(c, o):
    """Someone facing us offers a handshake: his right arm grows from `bahu` (his shoulder, from the origin in own
    units) out to the left, thumb up, open palm to us, fingers forward. Wrist at the origin."""
    c.push_group()  # a shadow lifts the arm towards us
    c.translate(12, 22)
    _salam(c, dict(o, kulit="#000000", bayang="#000000", lengan="#000000"))
    c.pop_group_to_source()
    c.paint_with_alpha(.18)
    _salam(c, o)


def _salam(c, o):
    k, b = o["kulit"], o["bayang"]
    bx, by = o["bahu"] or (110, -140)
    ex, ey = bx * .55, by * .3 + 10
    for i in range(71):
        u = i / 70
        x = (1 - u) ** 2 * bx + 2 * u * (1 - u) * ex
        y = (1 - u) ** 2 * by + 2 * u * (1 - u) * ey
        r = lerp(34, 47, u ** 1.2)
        if u < .46:
            el(c, x, y, r + 6, r + 6, o["lengan"] or k)
        else:
            el(c, x, y, r, r, k)
    c.save()
    c.scale(-1, 1)
    c.rotate(o["condong"])
    line(c, [(0, 0), (60, 2)], k, 94)
    for y0, xt, yt, w in ((60, 204, 80, 44), (30, 246, 46, 48), (-4, 260, 8, 50), (-38, 242, -32, 49)):  # little finger first
        _jari(c, [(112, y0), (lerp(112, xt, .6), lerp(y0, yt, .35)), (xt, yt)], w, k, b)
    c.new_path()  # palm
    c.move_to(-8, -52)
    c.curve_to(30, -76, 96, -74, 134, -60)
    c.curve_to(150, -20, 148, 48, 130, 82)
    c.curve_to(86, 94, 40, 78, -8, 54)
    c.close_path()
    col(c, k)
    c.fill()
    _jari(c, [(38, -24), (52, -106), (72, -176)], 50, k, b)  # thumb up
    el(c, 40, -14, 46, 36, k)
    for q in (((22, 34), (74, 24), (84, -28)), ((60, 62), (96, 40), (134, 34)), ((92, 4), (112, -6), (138, -10))):
        c.new_path()
        c.move_to(*q[0])
        c.curve_to(*q[1], *q[1], *q[2])
        garis(c, b, 5, .75)
    c.restore()


def tunjuk(c, o):
    """Pointing straight at the viewer: fist from the front, the index finger foreshortened, its tip big and close."""
    k, b = o["kulit"], o["bayang"]
    box(c, -58, -52, 118, 100, k, 40)
    for i in range(3):  # the other fingers stay folded, one under the other
        y = -14 + i * 24
        _jari(c, [(10, y), (50 - i * 4, y)], 23, k, b)
    _jari(c, [(-50, 26), (-14, 44), (14, 34)], 24, k, b)  # thumb, folded over them
    for warna, d in ((b, 5), (k, 0)):  # index: from the top knuckle towards us, wide at the tip
        for i in range(25):
            u = i / 24
            r = lerp(20, 37, u) + d
            el(c, lerp(6, -34, u), lerp(-40, -62, u), r, r, warna)
    el(c, -38, -64, 25, 24, "#F0BE92")
    for r in (9, 16):  # fingertip lines: seen from the front
        c.new_path()
        c.arc(-38, -58, r, pi * 1.15, pi * 1.85)
        garis(c, b, 3.5, .6)


def bekap(c, o):
    """A hand held flat over a mouth, which is at the origin: four fingers across, thumb along the cheek, the
    elbow out to the right and the sleeve back to his shoulder."""
    k, b = o["kulit"], o["bayang"]
    line(c, [(86, 36), (152, 142)], k, 48)  # forearm up from the elbow
    line(c, [(150, 146), (72, 100)], o["lengan"] or k, 62)  # sleeve back to the shoulder
    line(c, [(150, 146), (132, 112)], o["lengan"] or k, 58)
    _jari(c, [(62, 18), (70, -34), (62, -62)], 25, k, b)  # thumb
    for i, (y, x) in enumerate(((34, -34), (14, -50), (-6, -54), (-25, -42))):
        _jari(c, [(60, y + 10), (x, y)], 22, k, b)
    box(c, 30, -30, 66, 86, k, 30)
    for x, y in ((40, 40), (38, 20), (38, 1), (42, -16)):  # knuckles
        c.new_path()
        c.arc(x, y, 6, pi * .6, pi * 1.4)
        garis(c, b, 3, .7)


def sst(c, o):
    """Index finger upright on the lips, which are at the origin: "sst". Fist under the chin, the elbow out to the
    right, the sleeve back to the shoulder."""
    k, b = o["kulit"], o["bayang"]
    line(c, [(28, 88), (126, 176)], k, 48)  # forearm up from the elbow
    line(c, [(126, 180), (76, 92)], o["lengan"] or k, 64)
    line(c, [(126, 180), (92, 146)], o["lengan"] or k, 60)
    _jari(c, [(2, 62), (0, -20)], 25, k, b)  # the finger
    box(c, -8, -30, 16, 15, "#F0BE92", 7)
    box(c, -26, 42, 66, 56, k, 24)
    for i in range(3):  # folded fingers
        _jari(c, [(22 + i * 2, 58 + i * 15), (-14 + i * 3, 60 + i * 15)], 17, k, b)
    _jari(c, [(34, 82), (18, 60), (0, 54)], 18, k, b)  # thumb over them


def _plester(c, o, x, y, r, w=30):
    """A plaster round a finger, across the direction r."""
    if o["plester"]:
        c.save()
        c.translate(x, y)
        c.rotate(r)
        box(c, -13, -w / 2, 26, w, "#F6D9B8", 5)
        box(c, -13, -w / 2, 26, w, "#B98F5C", 5, .25)
        box(c, -7, -w / 2 + 4, 14, w - 8, "#FFF3DB", 3)
        c.restore()


def dua(c, o):
    """Two fingers up, palm to us: "two". The wrist is at the origin, the fingers rise to -150."""
    k, b = o["kulit"], o["bayang"]
    _jari(c, [(-16, -66), (-34 if o["jumlah"] > 1 else -20, -150)], 29, k, b)
    if o["jumlah"] > 1:
        _jari(c, [(14, -66), (30, -152)], 29, k, b)
    box(c, -42, -82, 84, 86, k, 32)
    if o["jumlah"] < 2:
        _jari(c, [(16, -72), (4, -48)], 24, k, b)
    for i, x in enumerate((-2, 26)):  # ring and little finger folded on the palm
        _jari(c, [(x + 12, -62 + i * 12), (x - 4, -34 + i * 8)], 23, k, b)
    _jari(c, [(-38, -28), (-10, -36), (16, -30)], 25, k, b)  # thumb over them
    if o["jumlah"] > 1:
        _plester(c, o, 25, -118, -1.4, 32)


def kepal(c, o):
    """A raised fist, fingers to us: "yes!". Origin: the wrist."""
    k, b = o["kulit"], o["bayang"]
    box(c, -46, -88, 92, 92, k, 34)
    for i in range(4):
        x = -34 + i * 23
        _jari(c, [(x, -78), (x, -46)], 23, k, b)
    _jari(c, [(-44, -30), (-14, -28), (16, -34)], 25, k, b)  # thumb across


def datar(c, o):
    """A hand resting flat on something, fingers to the right, seen from the side and a little from above. Origin: the knuckles."""
    k, b = o["kulit"], o["bayang"]
    if o["bahu"]:  # the whole arm in front of what is on the table
        x, y = o["bahu"]
        sx, sy = x * .52, y * .52 + 34
        line(c, [(-70, -22), (sx, sy), (x, y)], k, 48)
        line(c, [(lerp(x, sx, .62), lerp(y, sy, .62)), (x, y)], o["lengan"] or k, 66)
    line(c, [(-96, -34), (-30, -6)], k, 50)
    _jari(c, [(-24, 10), (6, 28), (34, 30)], 23, k, b)  # thumb, towards us
    for y0, xt, yt in ((-26, 66, -20), (-14, 78, -5), (0, 74, 10)):
        _jari(c, [(0, y0 + 2), (xt * .6, y0), (xt, yt)], 22, k, b)
    c.new_path()
    c.move_to(-58, -36)
    c.curve_to(-26, -46, 6, -42, 18, -28)
    c.curve_to(24, -6, 14, 14, -8, 18)
    c.curve_to(-34, 20, -54, 8, -64, -6)
    c.close_path()
    col(c, k)
    c.fill()
    for y in (-26, -11, 4):
        c.new_path()
        c.arc(14, y, 6, pi * .6, pi * 1.4)
        garis(c, b, 3, .7)
    _plester(c, o, 48, -11, .1, 25)


def belai(c, o):
    """A hand laid on someone's hair from the left, fingers bending down over it. Origin: the knuckles."""
    k, b = o["kulit"], o["bayang"]
    line(c, [(-88, 22), (-26, -4)], k, 46)
    for x, xt, yt in ((44, 92, 30), (30, 74, 44), (14, 52, 50), (-4, 28, 48)):
        _jari(c, [(x, -8), (lerp(x, xt, .7), 6), (xt, yt)], 24, k, b)
    c.new_path()
    c.move_to(-54, -20)
    c.curve_to(-26, -40, 26, -40, 52, -14)
    c.curve_to(48, 8, 8, 16, -30, 22)
    c.close_path()
    col(c, k)
    c.fill()
    _jari(c, [(-34, 14), (-20, 42), (0, 58)], 23, k, b)  # thumb
    line(c, [(-40, 2), (-32, 20)], k, 24)
    _plester(c, o, 73, 22, .9, 28)


def gambar(c, t, o):
    if o["arah"] == "kanan":
        c.scale(-1, 1)
    {"ulur": ulur, "telapak": telapak, "jari": jari, "jempol": jempol, "pergelangan": pergelangan,
     "jabat": jabat, "lengan_dekat": lengan_dekat, "punggung": punggung, "cubit": cubit, "salam": salam, "tunjuk": tunjuk, "bekap": bekap, "sst": sst, "dua": dua, "kepal": kepal, "datar": datar, "belai": belai}[o["pose"]](c, o)
