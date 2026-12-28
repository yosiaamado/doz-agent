from engine.gambar import *

OPSI = dict(jenis="laundry")
JENIS = {"laundry": ("LAUNDRY", "#CDE3EE", "#3F7FBF", "#B9D3E0"), "cukur": ("CUKUR", "#F8D79C", "#D9432F", "#EBC381"),
         "sayur": ("SAYUR", "#CFE6BE", "#2E8453", "#BBD6A6")}


def lapis(o):
    j = o["jenis"]
    nama, dinding, merek, garisnya = JENIS[j]

    def ruang(c):
        penuh(c, dinding)
        for i in range(-6, 26):
            box(c, i * 120, -700, 60, 1560, garisnya)
        box(c, -600, 860, 3200, 1200, "#A98C74")
        box(c, 560, 44, 800, 170, merek, 20)
        text(c, nama, 960, 174, 132, "#FFF9EC")
        if j == "laundry":
            for x in (520, 1190):
                box(c, x, 400, 230, 300, "#FFFFFF", 18)
                box(c, x, 400, 230, 50, "#9FB3C8", 18)
                el(c, x + 115, 570, 84, 84, "#9FB3C8")
                el(c, x + 115, 570, 66, 66, "#5FBBE0")
                el(c, x + 95, 590, 30, 22, "#FFFFFF", .7)
        elif j == "cukur":
            box(c, 640, 330, 640, 380, "#8E5836", 14)
            box(c, 660, 350, 600, 340, "#CDEBF0", 8)
            poly(c, [(720, 350), (820, 350), (700, 690), (660, 690), (660, 560)], "#FFFFFF", .5)
            for x in (540, 1340):  # barber's pole
                box(c, x, 360, 50, 300, "#FFFFFF", 22)
                for i in range(5):
                    poly(c, [(x, 400 + i * 52), (x + 50, 376 + i * 52), (x + 50, 398 + i * 52), (x, 422 + i * 52)], ("#D9432F", "#3F7FBF")[i % 2])
        else:
            for y in (440, 600):
                box(c, 500, y, 920, 18, "#7A4B34", 4)
                for i in range(12):
                    k = ("#57A96C", "#D9432F", "#F08A3C", "#7D5A9B")[(i // 3 + (y > 500)) % 4]
                    el(c, 540 + i * 76, y - 32, 36, 34, k)
                    line(c, [(540 + i * 76, y - 62), (548 + i * 76, y - 78)], "#2E8453", 8)

    def meja(c):
        box(c, 420, 800, 1080, 40, "#8E5836", 10)
        box(c, 440, 840, 1040, 330, merek)
        box(c, 440, 840, 1040, 12, "#000000", 0, .15)

    return [dict(gambar=ruang), dict(gambar=meja)]
