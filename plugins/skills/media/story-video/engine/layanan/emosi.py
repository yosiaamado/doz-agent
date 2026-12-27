"""The emotions a line can carry, and what each voice service is told.

piper has no emotion control: it only gets speed (tempo), pitch in semitones (nada) and
loudness in dB (keras). `tag` is for ElevenLabs v3 and v4, `gaya` for Gemini.
"""
EMOSI = {
    "datar": dict(tempo=1, nada=0, keras=0, tag="", gaya=""),
    "tenang": dict(tempo=.96, nada=-.2, keras=-1, tag="[calm]", gaya="tenang dan santai"),
    "hangat": dict(tempo=.95, nada=.2, keras=-1, tag="[warmly]", gaya="hangat dan akrab"),
    "senang": dict(tempo=1.05, nada=.8, keras=1, tag="[happy]", gaya="ceria"),
    "semangat": dict(tempo=1.1, nada=1, keras=2, tag="[excited]", gaya="semangat"),
    "bercanda": dict(tempo=1.06, nada=.6, keras=0, tag="[playfully]", gaya="bercanda, setengah ketawa"),
    "penasaran": dict(tempo=.98, nada=.5, keras=0, tag="[curious]", gaya="penasaran, bikin orang nunggu"),
    "kaget": dict(tempo=1.1, nada=1.5, keras=2, tag="[surprised]", gaya="kaget"),
    "bingung": dict(tempo=.94, nada=.5, keras=0, tag="[confused]", gaya="bingung"),
    "takut": dict(tempo=1.06, nada=.8, keras=-1, tag="[nervous]", gaya="takut, napas pendek"),
    "sedih": dict(tempo=.88, nada=-.8, keras=-2, tag="[sad]", gaya="sedih, pelan"),
    "haru": dict(tempo=.9, nada=-.3, keras=-2, tag="[emotional]", gaya="terharu, menahan tangis"),
    "marah": dict(tempo=1.08, nada=.4, keras=3, tag="[angry]", gaya="marah"),
    "tegas": dict(tempo=.97, nada=-.4, keras=1, tag="[firm]", gaya="tegas"),
    "bisik": dict(tempo=.92, nada=-.3, keras=-6, tag="[whispers]", gaya="berbisik"),
}
