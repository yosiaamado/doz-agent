"""Gemini TTS: 30 built-in voices plus a library, emotion through a short style note. See suara.md.

Per character: `voice` (a voice name or a `voice_...` ID), `model`, `gaya` (replaces the emotion's style note).
Written from the official API guide; no real call has been made from this repository yet.
"""
import base64
import json

from engine.layanan import SuaraGagal
from engine.layanan._kirim import kirim

BAYAR, KUNCI = True, "GEMINI_API_KEY"
CATATAN = ("gemini detects the language by itself and takes `emosi` as a style note. It has a free tier, but the key "
           "does not show which tier it is on, so every run is treated as paid.")
URL = "https://generativelanguage.googleapis.com/v1beta/interactions"


def _isi(teks, suara, emosi):
    kata = {"type": "text", "text": teks}
    gaya = suara.get("gaya", emosi["gaya"])
    if gaya:
        kata["annotations"] = [{"type": "speech_metadata", "style": gaya}]
    return {"model": suara.get("model", "gemini-3.8-flash-tts"),
            "input": [{"type": "user_input", "content": [kata]}],
            "response_format": {"type": "audio"},
            "generation_config": {"speech_config": [{"voice": suara.get("voice", "Kore")}]}}


def sidik(suara, emosi):
    return _isi("", suara, emosi)


def buat(teks, suara, emosi, tujuan, ctx):
    jawab = json.loads(kirim(URL, _isi(teks, suara, emosi), "x-goog-api-key", KUNCI, "application/json"))
    audio = [c["data"] for s in jawab.get("steps", []) if s.get("type") == "model_output"
             for c in s.get("content", []) if c.get("type") == "audio" and c.get("data")]
    if not audio:
        raise SuaraGagal("gemini sent no audio back")
    with open(tujuan, "wb") as f:
        f.write(base64.b64decode(audio[-1]))
