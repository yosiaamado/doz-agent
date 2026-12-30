from engine.gambar import *

OPSI = dict(kertas="MASKER\nHABIS", malam=True)


def lapis(o):
    def ruang(c):
        penuh(c, "#E4EFEA")
        box(c, -600, -700, 3200, 760, "#CFE3DB")
        box(c, 660, -96, 600, 150, "#2E8F5B", 20)
        text(c, "APOTEK", 1010, 14, 104, "#FFFFFF")
        box(c, 700, -40, 76, 28, "#FFFFFF", 4)
        box(c, 724, -64, 28, 76, "#FFFFFF", 4)
        box(c, 440, 90, 1040, 780, "#F7F4EA", 10)
        for r in range(4):  # the shelves: nothing on them
            y = 120 + r * 180
            for k in range(3):
                box(c, 462 + k * 336, y, 322, 156, "#DCE5DF", 4)
                box(c, 462 + k * 336, y, 322, 30, "#000000", 4, .06)
            box(c, 450, y + 156, 1020, 20, "#B9C9C1", 4)
            for k in range(6):
                box(c, 490 + k * 168, y + 159, 66, 14, "#FFD84D", 3)
        box(c, 520, 432, 40, 24, "#C9D3DA", 4)  # one lid somebody dropped
        box(c, -600, 870, 3200, 1100, "#B7C6C0")
        for i in range(10):
            line(c, [(960 + (i - 5) * 210, 880), (960 + (i - 5) * 460, 1900)], "#A5B6AF", 4)
        if o["kertas"]:
            c.save()
            c.translate(960, 390)
            c.rotate(-.035)
            box(c, -262, -152, 540, 330, "#000000", 6, .16)
            box(c, -270, -160, 540, 330, "#FFFFFF", 6)
            br = str(o["kertas"]).split("\n")
            for i, s in enumerate(br):
                text(c, s, 0, 0 + (i - (len(br) - 2) / 2) * 124 - 28, min(132, 132 * 480 / lebar_teks(c, s, 132)), "#D9432F" if i else "#24304F")
            box(c, -50, -178, 100, 34, "#F5E6A8", 0, .9)
            c.restore()
        if o["malam"]:
            box(c, -600, -700, 3200, 2600, "#141833", 0, .3)

    return [dict(gambar=ruang)]
