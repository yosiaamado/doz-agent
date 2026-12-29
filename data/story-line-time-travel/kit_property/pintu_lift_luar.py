from engine.gambar import *

OPSI = dict(buka=0, lantai="1", merah=0)


def gambar(c, t, o):
    """Lift doors seen from the corridor, with the car behind them. Origin: middle of the threshold; the opening is 320 x 722."""
    b = o["buka"]
    c.save()
    c.rectangle(-160, -722, 320, 722)
    c.clip()
    if b > 0:
        box(c, -160, -722, 320, 722, "#F6E7C2")
        box(c, -160, -722, 320, 60, "#FFF9E0")
        for x in (-96, 0, 96):
            box(c, x - 40, -640, 80, 470, "#EBD6A6", 8)
        box(c, -160, -300, 320, 12, "#C79A4E")
        box(c, -160, -96, 320, 96, "#B98A5C")
        o["_isi"](c)
    for q in (-1, 1):
        x = (-160 if q < 0 else 0) + q * 162 * b
        box(c, x, -722, 160, 722, "#C3CAD6")
        box(c, x + 20, -690, 120, 640, "#D3D9E3", 6)
        box(c, x + 20, -690, 10, 640, "#AEB6C5", 5)
        box(c, x + (154 if q < 0 else 0), -722, 6, 722, "#7F8798")
    c.restore()
    box(c, -176, -6, 352, 14, "#7F8798", 4)
    if o["lantai"] == "":
        return
    box(c, -84, -852, 168, 84, "#4A5070", 16)
    box(c, -76, -844, 152, 68, "#17141F", 11)
    k = 1 if not o["merah"] or sin(o["_t"] * 8) > -.3 else .35
    text(c, str(o["lantai"]), 0, -790, 58, "#FF6B57" if o["merah"] else "#FFB547", a=k)
