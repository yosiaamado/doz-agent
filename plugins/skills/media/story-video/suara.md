# Voices

Which service speaks, what it can do, what it costs. Read this when choosing a voice for a video or when a voice service fails.

**Checked 2026-12-27** against the pages listed at the end. Prices and models move: open the pages again before spending money or publishing a video that earns some.

| | piper | elevenlabs | gemini | rekaman |
|---|---|---|---|---|
| Indonesian | one voice | v3 and v4 both list it | both 3.8 TTS models list it | whatever is recorded |
| A voice per character | no: one voice at different pitch and speed | yes, by `voice_id` | yes, by `voice` | yes |
| Emotion per line | no: speed, pitch, loudness only | yes, audio tags | yes, style note | yes, by the reader |
| Speakers | 1 | no limit here (one request per line) | no limit here (one request per line) | no limit |
| Price | free | $0.08 per 1,000 characters | per second of audio, see below | free |
| A video that earns money | **no** | yes, on a paid plan | terms do not forbid it | yes, if the voice is yours or agreed |
| Key | none | `ELEVENLABS_API_KEY` | `GEMINI_API_KEY` | none |

- **Piper:** the voice's model card gives CC BY-NC-SA 4.0 for its training recordings, a non-commercial licence. Use it for drafts and timing. The program itself is GPL-3.0 and runs as a separate process.
- **ElevenLabs:** the default is `eleven_v3`; set `model: eleven_v4` for the newer one, same price, which ElevenLabs recommends over v3. The free plan has 10,000 characters a month, no commercial use, and no Voice Library voices through the API. Paid plans start at $6 a month. Their dialogue endpoint takes several speakers in one request (one page says no limit, the API reference says 10 voices; at most 2,000 characters); the engine sends one line at a time so each line can be redone and timed alone.
- **Gemini:** `gemini-3.8-flash-tts` costs $1 per million text tokens and $18 per million audio tokens from 2027-01-01 (half of that until 2026-12-31), at 25 audio tokens a second: about $0.027 per minute. `gemini-3.8-flash-lite-tts` is $12 instead of $18. The free tier costs nothing, but Google may use what you send to improve its products. One request handles at most 2 built-in voices, which does not matter one line at a time. Google claims no ownership of the result.
- The Gemini voices set in the kit were chosen from their one-word descriptions; nobody has listened to them in Indonesian yet. ElevenLabs has no default voices: the user picks them.

## Dialogue in a short vertical story

- Every character gets clearly their own voice, the narrator and the main character may share one. With the picture off, you know who speaks.
- Loud or fast for the one who wants something, flat and slower for the one who answers. The answer that gets the laugh is never performed as a joke.
- Keep the recorded speed near 1.0. A line that has to be sped up by more than 1.15 is too long: report it instead.

## Set it up

```yaml
suara:
  layanan: elevenlabs
  tokoh:
    narator: {voice_id: ..., stabil: 0.4}
    ibu: {voice_id: ..., tag: "[soft]"}
    doni: {layanan: gemini, voice: Fenrir}
```

1. The key goes into the environment variable, never into a file or the chat.
2. Run `cerita.py suara`. A paid service stops there and says how many characters it would voice.
3. Turn that into money with the table above, tell the user, and wait for a yes. Then add `--setuju-bayar`. A yes covers that run, not the next one.
4. Finished lines are cached. Changing one line pays for one line.

Own recordings: `layanan: rekaman`, files in `rekaman/<adegan>-<baris>.wav` (mp3, m4a, ogg and flac work too) beside the scene file. `cerita.py suara` lists every missing one with its text.

## Sources

- Piper voice: https://huggingface.co/rhasspy/piper-voices/blob/main/id/id_ID/news_tts/medium/MODEL_CARD
- ElevenLabs models and languages: https://elevenlabs.io/docs/overview/models
- ElevenLabs dialogue, speakers and commercial use: https://elevenlabs.io/docs/overview/capabilities/text-to-dialogue and https://elevenlabs.io/docs/api-reference/text-to-dialogue/convert
- ElevenLabs prices: https://elevenlabs.io/pricing/api and https://elevenlabs.io/pricing
- Gemini TTS: https://ai.google.dev/gemini-api/docs/speech-generation
- Gemini prices and terms: https://ai.google.dev/gemini-api/docs/pricing and https://ai.google.dev/gemini-api/terms
