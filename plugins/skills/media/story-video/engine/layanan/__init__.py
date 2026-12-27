"""Voice services. One module per service, all with the same shape:

  BAYAR      True when a call costs money (refused without the user's consent)
  KUNCI      environment variable holding the API key, or None
  CATATAN    what the service cannot do; shown before every voice run
  sidik(suara, emosi)                      what, besides the text, changes the result
  buat(teks, suara, emosi, tujuan, ctx)    writes a WAV to `tujuan`

`ctx` names the scene (`adegan`), the line (`baris`), the speaker (`siapa`) and the video's `folder`.

`suara` is the character's settings for this service (SUARA in kit_karakter/<name>.py,
overridden by `suara.tokoh` in the scene file); `emosi` is an entry of emosi.EMOSI.
"""
import importlib

NAMA = ("piper", "elevenlabs", "gemini", "rekaman")


class SuaraGagal(RuntimeError):
    pass


def ambil(nama):
    if nama not in NAMA:
        raise SuaraGagal(f"unknown voice service {nama!r}; use {', '.join(NAMA)}")
    return importlib.import_module(f"engine.layanan.{nama}")
