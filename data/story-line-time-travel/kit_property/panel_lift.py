from engine.gambar import *

OPSI = dict(lantai=19, jam="09.36", arah="turun")


def gambar(c, t, o):
    box(c, -262, -74, 524, 148, "#A9803F", 26)
    box(c, -252, -64, 504, 128, "#17141F", 20)
    line(c, [(0, -40), (0, 40)], "#3A3348", 4)
    if o["arah"] in ("turun", "naik"):
        q = 1 if o["arah"] == "turun" else -1
        y = 5 * sin(o["_t"] * 5) if o["arah"] == "turun" else 0
        poly(c, [(-222, -18 * q + y), (-178, -18 * q + y), (-200, 18 * q + y)], "#FFB547")
    n = o["lantai"]  # a gliding number passes every floor
    text(c, str(round(n) if isinstance(n, (int, float)) else n), -88, 36, 104, "#FFB547")
    jam = str(o["jam"])
    w = lebar_teks(c, jam, 78)
    if "." in jam and o["_t"] % 1 >= .5:  # the dot blinks once a second
        a, b = jam.split(".")
        text(c, a, 126 - w / 2, 27, 78, "#7CF0C0", rata="l")
        text(c, b, 126 + w / 2 - lebar_teks(c, b, 78), 27, 78, "#7CF0C0", rata="l")
    else:
        text(c, jam, 126, 27, 78, "#7CF0C0")
