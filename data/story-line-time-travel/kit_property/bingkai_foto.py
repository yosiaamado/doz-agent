from engine.gambar import *

OPSI = dict(buka=0, tebal=40, hangat=.16)


def gambar(c, t, o):
    """The scene as a printed photo: a white border along the edge of the screen. `buka` moves the border out of the picture."""
    sf = c.get_target()
    W, H = sf.get_width(), sf.get_height()
    c.identity_matrix()
    k = H / 1920
    u = o["buka"]
    if u >= 1:
        return
    m, bawah = o["tebal"] * k, 3.2 * o["tebal"] * k
    g = u * 5 * o["tebal"] * k
    x, y, w, h = m - g, m - g, W - 2 * m + 2 * g, H - m - bawah + 2.6 * g
    a = o["hangat"] * (1 - u)
    col(c, "#FFB45E", a)
    c.rectangle(0, 0, W, H)
    c.fill()
    for i in range(5):  # soft dark edge inside the border
        rr(c, x + i * 5 * k, y + i * 5 * k, w - i * 10 * k, h - i * 10 * k, 26 * k)
        c.set_line_width(12 * k)
        col(c, "#5A2E12", .07 * (1 - u))
        c.stroke()
    c.new_path()
    c.rectangle(-9, -9, W + 18, H + 18)
    rr(c, x, y, w, h, 22 * k)
    c.set_fill_rule(cr.FILL_RULE_EVEN_ODD)
    col(c, "#FFFDF6")
    c.fill()
    c.set_fill_rule(cr.FILL_RULE_WINDING)
