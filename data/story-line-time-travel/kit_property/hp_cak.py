from engine.gambar import *

OPSI = dict(atas="", pembuat="", judul="CAK GPT", tanya=[], masuk=0, ketik=0)


def gambar(c, t, o):
    """Cak GPT's screen over the whole picture. Origin: the phone's centre, 860 x 1430. Children (his face) come first, inside the round window at [0, -300]."""
    box(c, -430, -703, 860, 1430, "#000000", 90, .3)
    box(c, -430, -715, 860, 1430, "#23233A", 90)
    c.save()
    rr(c, -402, -687, 804, 1374, 66)
    c.clip()
    box(c, -402, -687, 804, 1374, "#E4F2EA")
    y = -687
    if o["atas"]:
        box(c, -402, y, 804, 92, "#E8743B")
        text(c, str(o["atas"]), 0, y + 70, 58, "#FFF9EC")
        y += 92
    if o["pembuat"]:
        box(c, -402, y, 804, 150, "#FFD84D")
        s = "PEMBUAT: " + str(o["pembuat"])
        text(c, s, 0, y + 108, min(94, 94 * 740 / lebar_teks(c, s, 94)), "#7A2E1E")
        y += 150
    box(c, -402, y, 804, 108, "#2F7F77")
    text(c, str(o["judul"]), 0, y + 82, 78, "#FFF9EC")
    r = 232
    cy = -300 if not o["pembuat"] else -60
    u = o["_t"] % 1.8 / 1.8
    el(c, 0, cy, r + 60 * u, r + 60 * u, "#8FCDB4", .5 * (1 - u))
    el(c, 0, cy, r, r, "#BFE3D3")
    c.save()
    c.new_path()
    c.arc(0, cy, r, 0, 2 * pi)
    c.clip()
    c.translate(0, cy)
    o["_isi"](c)
    c.restore()
    n = float(o["masuk"])
    q = [str(x) for x in o["tanya"]]
    if q and n > 0:  # the questions push each other up; the newest one is at the bottom
        c.save()
        c.rectangle(-402, cy + r + 12, 804, 344 - (cy + r + 12))
        c.clip()
        y = 336
        for i in range(min(len(q), math.ceil(n)) - 1, -1, -1):
            baris, akhir = q[i].split("\n"), i == len(q) - 1
            h = 28 + 58 * len(baris)
            u = cl(n - i)
            y -= (h + 14) * u
            uk = min(52 if akhir else 46, *(46 * 700 / lebar_teks(c, b, 46) for b in baris))
            w = max(lebar_teks(c, b, uk) for b in baris) + 60
            warna = "#FFD84D" if akhir else "#FFFFFF"
            box(c, 380 - w, y, w, h, warna, 30)
            poly(c, [(340, y + h - 26), (394, y + h + 10), (372, y + h - 50)], warna)
            for j, b in enumerate(baris):
                text(c, b, 380 - w / 2, y + 43 + j * 58 + uk * .35, uk, TINTA)
        c.restore()
    box(c, -402, 556, 804, 140, "#CFE5DA")
    if o["ketik"]:
        a = cl(o["ketik"])
        box(c, -376, 470, 752, 150, "#FFFFFF", 40, a)
        text(c, str(o["judul"]) + " SEDANG MENGETIK", 0, 524, 44, "#2F7F77")
        for i in range(3):
            el(c, -46 + i * 46, 578 - 12 * max(0, sin(o["_t"] * 7 - i * .9)), 15, 15, "#2F7F77", a)
    else:
        box(c, -370, 584, 600, 78, "#FFFFFF", 39)
        el(c, 312, 623, 42, 42, "#2F7F77")
        poly(c, [(298, 602), (298, 644), (334, 623)], "#FFF9EC")
    c.restore()
