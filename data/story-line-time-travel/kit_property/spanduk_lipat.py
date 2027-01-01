from engine.gambar import *

OPSI = dict(tulisan="NALA")


def gambar(c, t, o):
    """The banner for Nala, folded and held against a chest. Origin: its middle; 210 x 130. The arms that hold it come after it."""
    box(c, -101, -59, 210, 130, "#000000", 12, .16)
    for i, warna in enumerate(("#C98F2B", "#E9B93A", "#FFD84D")):
        box(c, -105 + i * 2, -52 - i * 7, 210 - i * 4, 122, warna, 12)
    text(c, str(o["tulisan"]), 0, 2, 50, "#D9432F")
    for q in (-1, 1):
        line(c, [(q * 92, -58), (q * 110, -30), (q * 102, 4)], "#5E4636", 5)
