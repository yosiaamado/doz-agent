from engine.gambar import *

OPSI = dict(nama="PAK WIRA", jari="", warna="#474D5E")


def gambar(c, t, o):
    """A business card: a name and a gold line. Origin: its middle; 420 x 250."""
    box(c, -204, -118, 420, 252, "#000000", 16, .2)
    box(c, -210, -126, 420, 252, "#FFFDF6", 14)
    box(c, -210, -126, 420, 62, o["warna"], 14)
    box(c, -210, -84, 420, 20, o["warna"])
    box(c, -210, -66, 420, 9, "#F0B429")
    s = str(o["nama"])
    text(c, s, 0, 34, min(84, 84 * 372 / lebar_teks(c, s, 84)), "#2B3450")
    for i, w in enumerate((230, 150)):
        box(c, -w / 2, 66 + i * 24, w, 10, "#C9BFA8", 5)
    if o["jari"]:
        k = o["jari"]
        for i in range(3):
            line(c, [(232, 58 + i * 28), (186 - (i == 1) * 8, 54 + i * 28)], k, 27)
