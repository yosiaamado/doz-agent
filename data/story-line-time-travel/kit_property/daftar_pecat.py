from engine.gambar import *

OPSI = dict(geser=0, coret=0, tulis=0, tinggi=1150)
_DEPAN = ("Adi", "Bela", "Candra", "Dewi", "Eko", "Fitri", "Gilang", "Hana", "Iwan", "Juli", "Kiki", "Lina", "Made", "Nita", "Oki", "Putri", "Rizal", "Santi", "Tono", "Umi", "Vina", "Wawan", "Yuni", "Zaki")
_BAGIAN = ("kasir", "kasir", "barista", "kasir", "gudang", "kasir", "kurir")


def nama(n):
    return "Wulan, kasir" if n == 100 else f"{_DEPAN[(n * 7 + n // 24) % 24]}, {_BAGIAN[n * 3 % 7]}"


def gambar(c, t, o):
    """Paper list of a hundred names, 780 wide. Origin: its centre. `geser` 0 shows 1 and on, 1 ends at 100."""
    h = o["tinggi"]
    box(c, -382, -h / 2 + 14, 780, h, "#000000", 12, .22)
    box(c, -390, -h / 2, 780, h, "#FFFDF6", 12)
    c.save()
    rr(c, -390, -h / 2, 780, h, 12)
    c.clip()
    jarak, atas = 104, -h / 2 + 200
    muat = (h - 200) / jarak
    g = o["geser"] * (100 - muat + .35)
    for n in range(max(1, int(g)), min(100, int(g + muat) + 2) + 1):
        y = atas + (n - 1 - g) * jarak + 70
        text(c, f"{n}.", -350, y, 58, "#8A7A70", rata="l")
        akhir = n == 100 and o["coret"] > 0
        w = text(c, nama(n), -214, y, 58, "#B9B2A6" if akhir else "#24304F", rata="l")
        line(c, [(-350, y + 28), (350, y + 28)], "#E3DCCB", 4)
        if akhir:
            line(c, [(-222, y - 18), (-222 + (w + 16) * cl(o["coret"]), y - 24)], "#D9432F", 12)
    if o["tulis"] > 0:  # her own hand, over the crossed-out name
        y = atas + (99 - g) * jarak + 58
        c.save()
        c.translate(178, y)
        c.rotate(-.09)
        s = "SARI"[:max(1, round(4 * cl(o["tulis"])))]
        x = -lebar_teks(c, "SARI", 118) / 2
        text(c, s, x, 10, 118, "#D9432F", rata="l", tepi="#FFFDF6", tebal_tepi=20)
        c.restore()
    box(c, -390, -h / 2, 780, 176, "#D9432F")
    text(c, "DIPECAT", 0, -h / 2 + 128, 132, "#FFF9EC")
    c.restore()
    o["_catat"]("daftar dipecat", -350, -h / 2 + 20, 350, -h / 2 + 170)
