"""The user's own recordings: rekaman/<adegan>-<baris>.wav (or .mp3 .m4a) next to the scene file."""
import os
import subprocess

from engine.layanan import SuaraGagal

BAYAR, KUNCI = False, None
CATATAN = "recordings are used as they are: `emosi` is a note for whoever is reading."


def berkas(ctx):
    for akhiran in ("wav", "mp3", "m4a", "ogg", "flac"):
        p = os.path.join(ctx["folder"], "rekaman", f"{ctx['adegan']}-{ctx['baris']}.{akhiran}")
        if os.path.exists(p):
            return p


def sidik(suara, emosi):
    return {}


def sidik_berkas(ctx):
    p = berkas(ctx)
    return [os.path.getsize(p), os.path.getmtime(p)] if p else None


def buat(teks, suara, emosi, tujuan, ctx):
    p = berkas(ctx)
    if not p:
        raise SuaraGagal(f"record rekaman/{ctx['adegan']}-{ctx['baris']}.wav: \"{teks}\"")
    h = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-ac", "1", "-ar", "44100", tujuan], capture_output=True, text=True)
    if h.returncode:
        raise SuaraGagal(f"cannot read {p}: {h.stderr.strip()[-300:]}")
