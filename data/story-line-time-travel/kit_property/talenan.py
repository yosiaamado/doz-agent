from engine.gambar import *

OPSI = dict(iris=.2, utuh=2)


def gambar(c, t, o):
    """Mbah's chopping board: whole carrots and the slices, `iris` 0 to 1 from a few to a mountain. Origin: the middle of its underside, on a table."""
    n = int(round(4 + 60 * o["iris"]))
    r = random.Random(11)
    box(c, -170, -18, 340, 18, "#B5834E", 8)
    box(c, -170, -24, 340, 14, "#D3A269", 7)
    for i in range(int(o["utuh"])):
        y = -36 - i * 24
        c.new_path()
        c.move_to(-160, y - 15)
        c.curve_to(-120, y - 20, -70, y - 10, -34, y + 2)
        c.curve_to(-70, y + 14, -130, y + 18, -160, y + 13)
        c.close_path()
        col(c, "#E8792B")
        c.fill()
        for q in (-12, 0, 12):
            line(c, [(-160, y), (-196, y + q)], "#5FA85A", 8)
        line(c, [(-130, y - 8), (-126, y + 2)], "#C9621C", 4)
    lebar, tumpuk = 60 + 50 * o["iris"], 20 + 170 * o["iris"]
    titik = []
    for i in range(n):
        u = (i + .5) / n
        x = (r.random() * 2 - 1) * lebar * (1 - u * .8)
        titik.append((70 + x, -32 - u * tumpuk))
    for x, y in titik:
        el(c, x, y + 4, 22, 13, "#C9621C")
        el(c, x, y, 22, 13, "#F28B3C")
        el(c, x, y, 9, 5, "#F7AE6B")
