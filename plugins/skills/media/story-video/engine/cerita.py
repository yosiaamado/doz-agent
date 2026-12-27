#!/usr/bin/env python3
"""story-video command line. Run it with any Python 3.10+; it moves itself into the
environment that `siapkan --pasang` creates.

  cerita.py siapkan [--pasang]           what is missing on this machine / install it
  cerita.py kit                          every kit part and its one-line summary
  cerita.py cek     NASKAH               mistakes in a scene file
  cerita.py suara   NASKAH               voices, then the real length of every line
  cerita.py contoh  NASKAH [--waktu 1,2] one contact sheet per scene + overlap warnings
  cerita.py render  NASKAH               finished mp4; only scenes that changed are redrawn

Options for the last four: --format 16:9|9:16  --adegan id,id  --layanan piper|rekaman|...
  --tanpa-suara (contoh only)  --setuju-bayar (only after the user agreed to the amount)
Everything is written next to the scene file: suara/, contoh/<format>/, hasil/.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.dont_write_bytecode = True


def _pindah_venv():
    """Re-runs in the prepared environment when this Python lacks the packages."""
    from importlib.util import find_spec
    if all(find_spec(m) for m in ("numpy", "cv2", "yaml", "soundfile", "scipy")) and (find_spec("cairo") or find_spec("cairocffi")):
        return
    from engine.siapkan import python_venv
    py = python_venv()
    if not os.path.exists(py) or os.environ.get("STORY_VIDEO_DALAM"):
        sys.exit("python packages are missing: run `cerita.py siapkan`, then `cerita.py siapkan --pasang` once the user agrees")
    import subprocess
    sys.exit(subprocess.run([py, os.path.abspath(__file__), *sys.argv[1:]], env={**os.environ, "STORY_VIDEO_DALAM": "1"}).returncode)


def _siapkan(a):
    from engine import siapkan
    if a.pasang:
        siapkan.pasang()
    kurang = siapkan.periksa()
    for apa, cara, bisa in kurang:
        print(f"missing: {apa} -> {cara}{' (--pasang does this)' if bisa else ''}")
    print("ready" if not kurang else "not ready")
    return 1 if kurang else 0


def _kit(a):
    from engine.kit import JENIS, Kit
    kit = Kit(a.folder)
    for jenis in JENIS:
        print(f"\nkit_{jenis}/")
        for nama, p in kit.daftar(jenis).items():
            md = p[:-3] + ".md"
            baris = [x.strip() for x in open(md, encoding="utf-8")] if os.path.exists(md) else []
            ringkas = next((x for x in baris if x and not x.startswith("#")), "NO .md FILE: write one")
            print(f"  {nama:20} {ringkas}")
    return 0


def _buka(a):
    from engine import naskah
    from engine.kit import Kit
    folder = os.path.dirname(os.path.abspath(a.naskah))
    d, kit = naskah.baca(a.naskah, a.format), Kit(folder)
    salah = naskah.periksa(d, kit)
    if salah:
        raise naskah.NaskahSalah("\n".join(salah))
    pilih = a.adegan.split(",") if a.adegan else None
    for x in pilih or []:
        if x not in [ad["id"] for ad in d["adegan"]]:
            raise naskah.NaskahSalah(f"--adegan: no scene {x!r}")
    return d, kit, folder, pilih


def _jadwal(d, jadwal):
    for ad, j, s in jadwal:
        garis = "  ".join(f"{k} {t:.2f}+{l:.2f}" for k, (t, l) in j["garis"].items())
        print(f"  {s:6.2f}s  {ad['id']:16} {j['durasi']:5.2f}s  {garis}")
    print(f"  total {jadwal[-1][2] + jadwal[-1][1]['durasi']:.2f}s")


def _jalan(a):
    from engine import naskah, render, suara
    d, kit, folder, pilih = _buka(a)
    if a.perintah == "cek":
        print(f"ok: {len(d['adegan'])} scenes. Lengths below are estimates until `suara` runs.")
        _jadwal(d, render.susun(d))
        return 0
    bunyi = None if a.tanpa_suara else suara.buat(d, kit, folder, a.layanan, a.setuju_bayar)
    jadwal = render.susun(d, bunyi)
    if a.perintah == "suara":
        _jadwal(d, jadwal)
        return 0
    cap = d["format"].replace(":", "x")
    if a.perintah == "contoh":
        waktu = [float(x) for x in a.waktu.split(",")] if a.waktu else None
        for p, masalah in render.contoh(d, jadwal, bunyi, folder, os.path.join(folder, "contoh", cap), pilih, waktu):
            print(p)
            for m in masalah:
                print(f"  ! {m}")
        return 0
    from engine import campur
    keluar = os.path.join(folder, "hasil", cap)
    klip = render.klip(d, jadwal, bunyi, folder, keluar, pilih, a.ulang)
    kurang = [ad["id"] for (ad, _, _), k in zip(jadwal, klip) if not os.path.exists(k)]
    if kurang:
        print(f"not joined: scenes {', '.join(kurang)} changed too; render them as well")
        return 1
    wav = os.path.join(keluar, "suara.wav")
    campur.buat(d, jadwal, bunyi, folder, wav)
    nama = re.sub(r"[^\w-]+", "_", d["judul"]).strip("_") or "video"
    tujuan = os.path.join(folder, "hasil", f"{nama}_{cap}.mp4")
    render.gabung(klip, wav, tujuan)
    render.bersihkan(keluar, klip)
    print(tujuan)
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="perintah", required=True)
    s.add_parser("siapkan").add_argument("--pasang", action="store_true")
    s.add_parser("kit").add_argument("folder", nargs="?")
    for nama in ("cek", "suara", "contoh", "render"):
        q = s.add_parser(nama)
        q.add_argument("naskah")
        q.add_argument("--format", choices=("16:9", "9:16"))
        q.add_argument("--adegan")
        q.add_argument("--layanan")
        q.add_argument("--waktu")
        q.add_argument("--tanpa-suara", action="store_true")
        q.add_argument("--setuju-bayar", action="store_true")
        q.add_argument("--ulang", action="store_true", help="redraw even when nothing changed")
    a = p.parse_args()
    if a.perintah == "siapkan":
        return _siapkan(a)
    if a.perintah == "kit":
        return _kit(a)
    if getattr(a, "tanpa_suara", False) and a.perintah not in ("contoh", "cek"):
        p.error("--tanpa-suara is for stills only")
    _pindah_venv()
    from engine.layanan import SuaraGagal
    from engine.naskah import NaskahSalah
    try:
        return _jalan(a)
    except (NaskahSalah, SuaraGagal) as e:
        print(e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
