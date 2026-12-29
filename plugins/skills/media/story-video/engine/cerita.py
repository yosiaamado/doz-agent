#!/usr/bin/env python3
"""story-video command line. Run it with any Python 3.10+; it moves itself into the
environment that `siapkan --pasang` creates.

  cerita.py siapkan [--pasang]           what is missing on this machine / install it
  cerita.py kit                          every kit part and its one-line summary
  cerita.py baca    NASKAH [--simpan]    the script as text, for people; --simpan writes script.md beside it
  cerita.py cek     NASKAH               mistakes in a scene file
  cerita.py suara   NASKAH               voices, then the real length of every line
  cerita.py contoh  NASKAH [--waktu 1,2] one contact sheet per scene + overlap warnings
  cerita.py render  NASKAH               finished mp4; only scenes that changed are redrawn
  cerita.py periksa NASKAH               quality control of that mp4: measurements, transcript, sheets
  cerita.py mirip   NASKAH               how close this script is to your earlier videos
  cerita.py riset   KATA... [--hari 365] YouTube videos far above their channel's usual views

Options for cek, suara, contoh, render, periksa: --format 16:9|9:16  --adegan id,id  --layanan piper|rekaman|...
  --tanpa-suara (contoh only)  --tanpa-transkrip (periksa only)  --setuju-bayar (only after the user agreed to the amount)
Everything is written next to the scene file: the finished mp4, and suara/, contoh/<format>/, hasil/ (clips), qc/<format>/.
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
    from engine.kit import JENIS, KIT, Kit
    kit = Kit(a.folder)
    if not any(kit.daftar(j) for j in JENIS):
        print(f"no kit found in {', '.join(kit.akar)}\nput its kit_* folders in one of these, or point STORY_VIDEO_KIT at it")
        return 1
    print(f"save new parts in: {KIT}")
    for jenis in JENIS:
        print(f"\nkit_{jenis}/  in " + ", ".join(sorted({os.path.dirname(p) for p in kit.daftar(jenis).values()})))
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
    if d.get("penutup") and not os.path.exists(_penutup(d, folder, d["format"])[0]):
        salah.append(f"penutup: no scene file {d['penutup']}")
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


def _script(d):
    """The script as Markdown: what the user reads and revises."""
    from engine import naskah
    t, isi = 0., []
    for ad in d["adegan"]:
        lama = naskah.jadwal_adegan(ad, {b["id"]: naskah.taksir(b) for b in ad["naskah"]})["durasi"]
        isi += [f"## {ad['id']} · {ad['latar']['nama']} · {t:.0f}-{t + lama:.0f} dtk", ""]
        if ad.get("catatan"):
            isi += [f"*{str(ad['catatan']).strip()}*", ""]
        t += lama
        isi += [f"- `{b['id']}` **{str(b['siapa']).replace('_', ' ').upper()}** ({b.get('emosi', '?')}): {b['kata']}"
                + ("" if naskah.bersuara(b) else " [balon saja]") for b in ad["naskah"]] + [""]
    return "\n".join([f"# {d['judul']}", "", f"Perkiraan panjang: {t:.0f} detik.", ""] + isi)


def _tempat_script(path):
    return os.path.join(os.path.dirname(os.path.abspath(path)), "script.md")


def _simpan(path):
    from engine import naskah
    with open(_tempat_script(path), "w", encoding="utf-8", newline="\n") as f:
        f.write(_script(naskah.baca(path)))
    print(_tempat_script(path))
    return 0


def _script_beda(path):
    """True when script.md exists but no longer says what the scene file says."""
    from engine import naskah
    p = _tempat_script(path)
    if not os.path.exists(p):
        return False
    with open(p, encoding="utf-8") as f:
        return f.read().strip() != _script(naskah.baca(path)).strip()


def _baca(path):
    from engine import naskah
    d, t = naskah.baca(path), 0.
    print(f"# {d['judul']}")
    for ad in d["adegan"]:
        lama = naskah.jadwal_adegan(ad, {b["id"]: naskah.taksir(b) for b in ad["naskah"]})["durasi"]
        print(f"\n[{ad['id']}] {ad['latar']['nama']}, about {t:.0f}-{t + lama:.0f} s" + (f". {ad['catatan']}" if ad.get("catatan") else ""))
        t += lama
        for b in ad["naskah"]:
            print(f"  {b['id']} {str(b['siapa']).upper()} ({b.get('emosi', 'NO EMOTION')}): {b['kata']}"
                  + ("" if naskah.bersuara(b) else "  [bubble only]"))
    print(f"\nabout {t:.0f} s; the voices decide the real length")
    return 0


def _mp4(d, folder):
    nama = re.sub(r"[^\w-]+", "_", d["judul"]).strip("_") or "video"
    return os.path.join(folder, f"{nama}_{d['format'].replace(':', 'x')}.mp4")


def _penutup(d, folder, format_):
    """(scene file, finished video) of the closing that is shared by a series, or (None, None)."""
    from engine import naskah
    if not d.get("penutup"):
        return None, None
    p = os.path.normpath(os.path.join(folder, str(d["penutup"])))
    return p, _mp4(naskah.baca(p, format_), os.path.dirname(p)) if os.path.isfile(p) else None


def _periksa(a, d, jadwal, bunyi, folder):
    from engine import qc
    video = _mp4(d, folder)
    if not os.path.exists(video):
        sys.exit(f"nothing to check: {video} is missing")
    lapor, p = qc.periksa(video, d, jadwal, bunyi, folder, not a.tanpa_transkrip, _penutup(d, folder, d["format"])[1])
    print(f"{video}\n{lapor['ukuran']}")
    for m in lapor["masalah"]:
        print(f"FAIL {m['jenis']:7} {m['adegan']:16} {m['apa']}")
    print(f"{len(lapor['masalah'])} problems, {len(lapor['baris'])} voiced lines checked")
    for k, v in lapor["ganti_varian"].items():
        print(f"look: {k} appears as " + "; ".join(f"{x} in {', '.join(y)}" for x, y in v.items()))
    for b in lapor["baris"]:
        if .8 <= b.get("cocok", 1) < .98:
            print(f"listen: {b['adegan']}.{b['baris']} written \"{b['naskah']}\", heard \"{b['terdengar']}\"")
    for k in lapor["periksa_fakta"]:
        print(f"fact: {k}")
    print("sheets:", *lapor["lembar"], sep="\n  ")
    print(f"report: {p}")
    return 1 if lapor["masalah"] else 0


def _jalan(a):
    from engine import naskah, render, suara
    d, kit, folder, pilih = _buka(a)
    if a.perintah == "cek":
        print(f"ok: {len(d['adegan'])} scenes. Lengths below are estimates until `suara` runs.")
        _jadwal(d, render.susun(d))
        if _script_beda(a.naskah):
            print("script.md differs from this file: carry over what the user edited there, then `baca --simpan`")
        return 0
    if a.perintah == "thumbnail":
        ad, j, _ = render.susun(d)[0]
        nama = f"thumbnail_{d['format'].replace(':', 'x')}.png"
        for m in render.gambar(ad, j, d["format"], folder, os.path.join(folder, nama), float(a.waktu or j["durasi"] / 2)):
            print(f"  ! {m}")
        print(os.path.join(folder, nama))
        return 0
    if a.perintah == "periksa":
        kurang = [r for r in suara.rencana(d, kit, folder, a.layanan) if not os.path.exists(r["berkas"])]
        if kurang:
            sys.exit(f"{len(kurang)} lines changed since the last render: render first, then check")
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
    if a.perintah == "periksa":
        return _periksa(a, d, jadwal, bunyi, folder)
    from engine import campur
    keluar = os.path.join(folder, "hasil", cap)
    asal, penutup = _penutup(d, folder, d["format"])
    if penutup and not os.path.exists(penutup):
        sys.exit(f"the closing is not rendered yet: run `render {asal}` once, then this again")
    klip = render.klip(d, jadwal, bunyi, folder, keluar, pilih, a.ulang)
    kurang = [ad["id"] for (ad, _, _), k in zip(jadwal, klip) if not os.path.exists(k)]
    if kurang:
        print(f"not joined: scenes {', '.join(kurang)} changed too; render them as well")
        return 1
    wav = os.path.join(keluar, "suara.wav")
    campur.buat(d, jadwal, bunyi, folder, wav)
    tujuan = _mp4(d, folder)
    render.gabung(klip, wav, tujuan, penutup)
    render.bersihkan(keluar, klip)
    print(tujuan)
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="perintah", required=True)
    s.add_parser("siapkan").add_argument("--pasang", action="store_true")
    s.add_parser("kit").add_argument("folder", nargs="?")
    for nama in ("cek", "suara", "contoh", "thumbnail", "render", "periksa"):
        q = s.add_parser(nama)
        q.add_argument("naskah")
        q.add_argument("--format", choices=("16:9", "9:16"))
        q.add_argument("--adegan")
        q.add_argument("--layanan")
        q.add_argument("--waktu")
        q.add_argument("--tanpa-suara", action="store_true")
        q.add_argument("--tanpa-transkrip", action="store_true")
        q.add_argument("--setuju-bayar", action="store_true")
        q.add_argument("--ulang", action="store_true", help="redraw even when nothing changed")
    s.add_parser("mirip").add_argument("naskah")
    q = s.add_parser("baca")
    q.add_argument("naskah")
    q.add_argument("--simpan", action="store_true", help="write script.md next to the scene file")
    q = s.add_parser("riset")
    q.add_argument("kata", nargs="+", help="each argument is one search, 100 of the 10,000 free daily units")
    q.add_argument("--hari", type=int, default=365)
    a = p.parse_args()
    if a.perintah == "siapkan":
        return _siapkan(a)
    if a.perintah == "kit":
        return _kit(a)
    if a.perintah == "riset":
        from engine import riset
        return riset.jalankan(a.kata, a.hari)
    if getattr(a, "tanpa_suara", False) and a.perintah not in ("contoh", "cek"):
        p.error("--tanpa-suara is for stills only")
    _pindah_venv()
    from engine.layanan import SuaraGagal
    from engine.naskah import NaskahSalah
    try:
        if a.perintah == "mirip":
            from engine import arsip
            return arsip.banding(a.naskah)
        if a.perintah == "baca":
            return _simpan(a.naskah) if a.simpan else _baca(a.naskah)
        return _jalan(a)
    except (NaskahSalah, SuaraGagal) as e:
        print(e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
