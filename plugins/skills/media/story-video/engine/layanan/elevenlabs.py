"""ElevenLabs v3 (or v4): each character their own voice, emotion through audio tags. See suara.md.

Per character: `voice_id` (required, from your ElevenLabs voices), `model`, `stabil` (0-1, lower is more
emotional), `tag` (an extra audio tag on every line).
Written from the official API reference; no real call has been made from this repository yet.
"""
import wave

from engine.layanan import SuaraGagal
from engine.layanan._kirim import kirim

BAYAR, KUNCI = True, "ELEVENLABS_API_KEY"
CATATAN = ("elevenlabs acts out `emosi` through audio tags, which are not exact: listen before the full render. "
           "Commercial use needs a paid plan.")
URL = "https://api.elevenlabs.io/v1/text-to-dialogue?output_format=pcm_24000"


def _isi(teks, suara, emosi):
    tag = " ".join(x for x in (suara.get("tag"), emosi["tag"]) if x)
    return {"inputs": [{"text": f"{tag} {teks}".strip(), "voice_id": suara.get("voice_id")}],
            "model_id": suara.get("model", "eleven_v3"), "language_code": "id",
            "settings": {"stability": suara.get("stabil", .5)}}


def sidik(suara, emosi):
    return _isi("", suara, emosi)


def buat(teks, suara, emosi, tujuan, ctx):
    if not suara.get("voice_id"):
        raise SuaraGagal(f"no ElevenLabs voice for {ctx['siapa']}: set suara.tokoh.{ctx['siapa']}.voice_id")
    pcm = kirim(URL, _isi(teks, suara, emosi), "xi-api-key", KUNCI, "*/*")
    with wave.open(tujuan, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(24000)
        w.writeframes(pcm[:len(pcm) // 2 * 2])
