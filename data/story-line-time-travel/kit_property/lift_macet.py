from engine.gambar import *

OPSI = dict(teks="LIFT MACET", nyala=1)


def gambar(c, t, o):
    """A lift stuck between two floors, cut open so that we see who is in it. Origin: the middle of the car, 380x360."""
    box(c, -226, -330, 452, 650, "#6E7690", 14)  # the shaft
    box(c, -206, -316, 412, 622, "#4A5070", 6)
    for y in (-232, 236):  # the floors it should have stopped at
        box(c, -226, y, 452, 18, "#C9CFDC")
    for x in (-150, 150):
        line(c, [(x, -316), (x, 306)], "#6E7690", 7)
    for x in (-14, 14):  # cables
        line(c, [(x, -316), (x, -186)], "#1F2335", 7)
    box(c, -196, -186, 392, 372, "#1F2335", 14)
    box(c, -180, -170, 360, 340, "#B98A5C")
    for i in range(1, 6):
        line(c, [(-180 + i * 60, -170), (-180 + i * 60, 170)], "#A37547", 4)
    box(c, -180, 40, 360, 9, "#E3C067")
    box(c, -110, -170, 220, 16, "#FFF6CF", 6)
    glow(c, 0, -150, 230, "#FFF0B8", .5)
    c.save()
    c.rectangle(-180, -170, 360, 340)
    c.clip()
    o["_isi"](c)
    for q in (-1, 1):  # its two doors, seen from the edge
        box(c, q * 172 - 16, -170, 32, 340, "#8A93A5")
        line(c, [(q * 154, -170), (q * 154, 170)], "#5E6680", 4)
    c.restore()
    if o["teks"]:
        k = o["nyala"] * (.55 + .45 * (sin(o["_t"] * 7) > 0))
        w = lebar_teks(c, str(o["teks"]), 44) + 50
        box(c, -w / 2, -300, w, 66, "#1F2335", 12)
        text(c, str(o["teks"]), 0, -252, 44, "#FF6B57", a=max(.35, k))
        o["_catat"]("lift", -w / 2, -292, w / 2, -240)
