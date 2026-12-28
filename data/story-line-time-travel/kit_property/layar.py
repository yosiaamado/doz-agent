from engine.gambar import *

OPSI = dict(goyang=0, laju=1)


def gambar(c, t, o):
    """Leaves the camera: children are placed in screen pixels of a 1080x1920 phone frame."""
    sf = c.get_target()
    W, H = sf.get_width(), sf.get_height()
    c.identity_matrix()
    c.translate((W - 1080 * H / 1920) / 2, 0)
    c.scale(H / 1920, H / 1920)
    g, q = o["goyang"], o["_t"] * o["laju"]
    c.translate(g * sin(q * 1.7), g * .7 * sin(q * 2.3 + 1))
    o["_isi"](c)
