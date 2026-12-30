from engine.gambar import *

OPSI = dict(buka=0, bagian="semua", waktu="malam")
_W, _H = 250, 490


def gambar(c, t, o):
    """Steel side door of `gudang`. Origin: the middle of its threshold. `belakang`: frame and what is outside; `daun`: the leaf."""
    if o["bagian"] in ("semua", "belakang"):
        box(c, -_W / 2 - 18, -_H - 18, _W + 36, _H + 18, "#3E4658", 6)
        malam = o["waktu"] == "malam"
        box(c, -_W / 2, -_H, _W, _H, "#101938" if malam else "#8FD3EC")
        c.save()
        c.rectangle(-_W / 2, -_H, _W, _H)
        c.clip()
        for i in range(6):
            h = 120 + (i * 71) % 130
            box(c, -_W / 2 + i * 48, -h - 40, 44, h, "#232C54" if malam else "#A9C9D6")
            if malam:
                for k in range(4):
                    if (i + k) % 3:
                        box(c, -_W / 2 + 8 + i * 48 + k % 2 * 18, -h - 26 + k // 2 * 30, 10, 14, "#F5C35B", 2)
        box(c, -_W / 2, -44, _W, 44, "#3A3F55" if malam else "#B9B4AA")
        c.restore()
    if o["bagian"] in ("semua", "daun"):
        u = cl(o["buka"])
        w = _W * (1 - .86 * u)  # hinge on the right: the leaf swings towards us and gets narrow
        x = _W / 2 - w
        s = 26 * sin(pi * min(u, .5))
        poly(c, [(x, -_H - s), (_W / 2, -_H), (_W / 2, 0), (x, s)], "#6B7284")
        poly(c, [(x + w * .12, -_H + 34 - s * .8), (x + w * .88, -_H + 34), (x + w * .88, -_H * .54), (x + w * .12, -_H * .54)], "#7D8599")
        poly(c, [(x + w * .12, -_H * .46), (x + w * .88, -_H * .46), (x + w * .88, -34), (x + w * .12, -34 + s * .8)], "#7D8599")
        box(c, x + w * .1, -_H * .5 - 9, max(6, 40 * (1 - u)), 18, "#F0B429", 8)
