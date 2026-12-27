"""How close a script is to the ones made before: shared wording, same opening, same set-up."""
import glob
import os
import re

from engine import naskah
from engine.kit import RUMAH, SKILL
from engine.qc import polos

PANJANG = 5  # words in a row that count as the same phrase


def _lama(kini):
    sini = os.path.dirname(os.path.abspath(kini))
    folder = {os.path.join(RUMAH, "video"), os.path.dirname(sini)}  # a series keeps its episodes side by side
    calon = {p for f in folder for pola in ("*.y*ml", "*.json") for p in glob.glob(os.path.join(glob.escape(f), "*", pola))}
    for p in sorted(calon) + sorted(glob.glob(os.path.join(SKILL, "contoh", "*.yaml"))):
        if os.path.dirname(os.path.abspath(p)) != sini:
            try:
                yield p, naskah.baca(p)
            except (naskah.NaskahSalah, ValueError, KeyError, TypeError, AttributeError):
                continue


def ciri(d):
    baris = [b for ad in d["adegan"] for b in ad["naskah"]]
    kata = polos(" ".join(b["kata"] for b in baris)).split()
    m = d.get("musik") or {}
    return dict(
        judul=d["judul"], pembuka=" ".join(b["kata"] for b in baris[:2]), penutup=" ".join(b["kata"] for b in baris[-2:]),
        latar=[ad["latar"]["nama"] for ad in d["adegan"]], musik=(m.get("gaya"), m.get("tempo"), m.get("geser", 0)),
        tokoh=sorted({it["karakter"] for ad in d["adegan"] for it in ad["isi"] if it.get("karakter")}),
        dialog=round(100 * sum(b["siapa"] != "narator" for b in baris) / max(1, len(baris))),
        frasa={" ".join(kata[i:i + PANJANG]) for i in range(len(kata) - PANJANG + 1)})


def banding(path):
    """Prints facts only; whether it is too similar is the critic's call."""
    kini, ada = ciri(naskah.baca(path)), False
    tulis = lambda k: print(f"  opens:  {k['pembuka']}\n  ends:   {k['penutup']}\n  places: {' > '.join(k['latar'])}\n"
                            f"  cast:   {', '.join(k['tokoh'])}; {k['dialog']}% of lines are dialogue; music {k['musik']}")
    print(f"THIS SCRIPT: {kini['judul']}")
    tulis(kini)
    dilihat = set()
    for p, d in _lama(path):
        lama = ciri(d)
        if (lama["judul"], lama["pembuka"]) in dilihat:
            continue
        dilihat.add((lama["judul"], lama["pembuka"]))
        ada, sama = True, sorted(kini["frasa"] & lama["frasa"])
        print(f"\nEARLIER: {lama['judul']} ({re.sub('^' + re.escape(os.path.expanduser('~')), '~', p)})")
        tulis(lama)
        print(f"  shared: {len(sama)} phrases of {PANJANG} words" + (f": {'; '.join(sama[:6])}" if sama else "")
              + f"; places in common: {', '.join(sorted(set(kini['latar']) & set(lama['latar']))) or 'none'}"
              + ("; same music settings" if kini["musik"] == lama["musik"] else ""))
    if not ada:
        print("\nno earlier scripts found on this machine")
    return 0
