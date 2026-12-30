from engine.gambar import *

OPSI = dict(waktu="siang", pintu="tutup", lampu=1)


def _langit(c, waktu):
    grad(c, 0, -120, 0, 860, {"malam": [(0, "#101938"), (1, "#3A3F78")], "sore": [(0, "#C4577A"), (.45, "#F08A4B"), (1, "#FFD98A")]}
         .get(waktu, [(0, "#8FD3EC"), (1, "#FFE9B8")]))


def lapis(o):
    malam, sore = o["waktu"] == "malam", o["waktu"] == "sore"

    def ruang(c):
        penuh(c, "#A9B4BC")
        for i in range(-10, 40):  # corrugated wall
            box(c, i * 56, -700, 22, 1560, "#98A5AF")
        box(c, -600, -700, 3200, 420, "#5E6979")
        for i in range(-1, 6):  # roof beams
            x = i * 420 - 60
            line(c, [(x, -290), (x + 210, -400), (x + 420, -290)], "#48515F", 16)
        box(c, -600, -300, 3200, 26, "#48515F")
        for x in (380, 780, 1180):  # high windows
            box(c, x - 14, -104, 388, 168, "#5E6979", 6)
            c.save()
            c.rectangle(x, -90, 360, 140)
            c.clip()
            _langit(c, o["waktu"])
            c.paint()
            if malam:
                for i in range(9):
                    el(c, x + 20 + i * 41, -76 + (i * 37) % 90, 3, 3, "#FFF9EC", .7)
            else:
                awan(c, x + 60, 10, .7, 4)
            c.restore()
            box(c, x + 175, -90, 10, 140, "#5E6979")
        box(c, -600, 860, 3200, 1100, "#B9B4AA")
        box(c, -600, 850, 3200, 14, "#7D7A76")
        for i in range(-3, 9):  # joints in the concrete
            line(c, [(960 + (i - 3) * 260, 866), (960 + (i - 3) * 620, 1900)], "#A8A298", 4)
        line(c, [(-600, 1080), (2600, 1080)], "#A8A298", 4)
        if o["pintu"] == "buka":
            box(c, 436, 116, 1048, 744, "#5E6979", 8)
            c.save()
            c.rectangle(460, 150, 1000, 710)
            c.clip()
            _langit(c, o["waktu"])
            c.paint()
            for i in range(9):
                h = 130 + (i * 83) % 170
                box(c, 450 + i * 118, 700 - h, 104, h, (("#7E4A6B", "#925673") if sore else ("#A9C9D6", "#BFD8E0"))[i % 2])
            box(c, 440, 640, 1040, 90, "#5E6B4A" if sore else "#57A96C")
            box(c, 440, 700, 1040, 180, "#B98B72" if sore else "#C9C2B2")
            c.restore()
            for i in range(3):
                box(c, 460, 122 + i * 26, 1000, 22, "#8A95A3", 4)
        else:
            box(c, 436, 116, 1048, 744, "#5E6979", 8)
            for i in range(18):
                box(c, 460, 130 + i * 41, 1000, 36, "#8A95A3" if i % 2 else "#7F8B9A", 4)
        for x in (560, 960, 1360):  # hanging lamps
            line(c, [(x, -280), (x, -214)], "#3A3F4E", 6)
            poly(c, [(x - 56, -170), (x + 56, -170), (x + 26, -216), (x - 26, -216)], "#E8743B")
            el(c, x, -168, 36, 9, "#FFF6CF" if o["lampu"] > .1 else "#8A93A5")
            if o["lampu"] > .1:
                glow(c, x, -150, 560, "#FFE9A8", .22 * o["lampu"])
        if malam:
            box(c, -600, -700, 3200, 2600, "#141833", 0, .16 + .4 * (1 - o["lampu"]))
        if sore:  # the room gets dark before the sky does; the evening falls in through the door
            box(c, -600, -700, 1060, 2600, "#2A1B3D", 0, .16 + .4 * (1 - o["lampu"]))
            box(c, 1460, -700, 1140, 2600, "#2A1B3D", 0, .16 + .4 * (1 - o["lampu"]))
            box(c, 460, -700, 1000, 850, "#2A1B3D", 0, .16 + .4 * (1 - o["lampu"]))
            box(c, 460, 860 if o["pintu"] == "buka" else 150, 1000, 1700, "#2A1B3D", 0, .16 + .4 * (1 - o["lampu"]))
            if o["pintu"] == "buka":
                poly(c, [(460, 862), (1460, 862), (1900, 1900), (20, 1900)], "#FFB26B", .3)

    return [dict(gambar=ruang)]
