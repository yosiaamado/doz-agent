from engine.gambar import *

OPSI = dict(nama="ARGA", umur="32 TAHUN", kerja="KARYAWAN", warna="#4E8FB8")


def gambar(c, t, o):
    """Staff card on a lanyard: a plain figure instead of a face."""
    line(c, [(-14, -160), (-60, -900)], o["warna"], 16)
    line(c, [(14, -160), (60, -900)], o["warna"], 16)
    box(c, -108, -142, 224, 357, "#000000", 18, .18)
    box(c, -112, -150, 224, 357, "#FFFDF6", 18)
    c.save()
    rr(c, -112, -150, 224, 357, 18)
    c.clip()
    box(c, -112, -150, 224, 46, o["warna"])
    c.restore()
    box(c, -24, -140, 48, 12, "#23233A", 6)
    box(c, -48, -90, 96, 96, "#DDE4EA", 10)
    c.save()
    rr(c, -48, -90, 96, 96, 10)
    c.clip()
    el(c, 0, 10, 40, 36, "#8A93A5")
    el(c, 0, -46, 22, 24, "#8A93A5")
    c.restore()
    text(c, str(o["nama"]), 0, 52, 46, TINTA)
    text(c, str(o["umur"]), 0, 84, 25, "#6E6E7A")
    box(c, -92, 98, 184, 42, o["warna"], 10)
    text(c, str(o["kerja"]), 0, 129, 27, "#FFF9EC")
