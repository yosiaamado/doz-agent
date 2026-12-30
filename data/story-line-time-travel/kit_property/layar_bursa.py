from engine.gambar import *

OPSI = dict(isi_layar="hitung", angka="60", naik=0, warna="#1E3A5F")


def gambar(c, t, o):
    """The wide screen of `panggung_peluncuran` as a stock exchange. Origin: its centre; 1064 x 504, words within 860 wide."""
    j = o["isi_layar"]
    c.save()
    rr(c, -532, -252, 1064, 504, 8)
    c.clip()
    box(c, -532, -252, 1064, 504, o["warna"])
    for i in range(-5, 6):
        line(c, [(i * 106, -252), (i * 106, 252)], "#FFFFFF", 2, .07)
    for i in range(-2, 3):
        line(c, [(-532, i * 100), (532, i * 100)], "#FFFFFF", 2, .07)
    if j == "hitung":
        text(c, "GOTONG MASUK BURSA", 0, -166, 62, "#FFF9EC")
        text(c, str(o["angka"]), 0, 96, 260, "#FFD84D")
        text(c, "DETIK LAGI", 0, 192, 72, "#FFF9EC")
    elif j == "baris":  # one line above everybody's head
        text(c, str(o["angka"]), -196, -76, min(92, 92 * 410 / lebar_teks(c, str(o["angka"]) or "0", 92)), "#FFD84D")
    elif j == "naik":  # climbs faster than anyone can read
        n = 26
        r = random.Random(3)
        p = [(-532 + i * 1064 / n, 214 - 420 * (i / n) ** 1.6 * o["naik"] + r.uniform(-16, 16) * (i < n)) for i in range(n + 1)]
        poly(c, p + [(532, 252), (-532, 252)], "#3FA66B", .45)
        line(c, p, "#7FE09B", 14)
        text(c, "GOTONG", -190, -140, 96, "#FFF9EC")
        poly(c, [(150, -140), (200, -222), (250, -140)], "#7FE09B")
        text(c, "NAIK", 340, -140, 84, "#7FE09B")
    elif j == "ai":
        text(c, "SEPTEMBER 2022", 0, -140, 74, "#FFD84D")
        text(c, "AI YANG BISA", 0, -20, 118, "#FFF9EC")
        text(c, "NGOBROL", 0, 100, 118, "#FFF9EC")
        text(c, "BUATAN GOTONG", 0, 204, 72, "#7FE09B")
    elif j == "mati":
        box(c, -532, -252, 1064, 504, "#14182B")
        poly(c, [(-420, -252), (-260, -252), (-480, 252), (-640, 252)], "#FFFFFF", .04)
    elif j == "nama":
        text(c, "GOTONG", 0, 60, 190, "#FFF9EC")
    c.restore()
    if j in ("hitung", "ai"):
        o["_catat"]("layar bursa", -430, -220, 430, 220)
