# Scene file format

One video is one YAML (or JSON) file. The engine reads it and renders; a video never needs code of its own. A complete example is `contoh/satu_hari_di_2008.yaml`; the names in the examples here (raka, doni, ibu) come from one kit, and yours may have others. Check a file with `cerita.py cek`: it lists every mistake at once.

World coordinates are **1920x1080 in both formats**, x to the right, y down, whatever the output is. `ya` and `tidak` are true and false. Quote anything with a colon (`"16:9"`, `"22:47"`).

## 1. The file

```yaml
judul: Satu Hari di 2008        # also names the mp4
format: "16:9"                  # or "9:16"; --format overrides it
suara:
  layanan: piper                # piper | elevenlabs | gemini | rekaman
  tokoh:                        # optional, per character
    ibu: {layanan: rekaman}     # or other settings of that service
musik: {gaya: hangat, tempo: 78, geser: 0}   # hangat | ceria | tegang | sendu | tanpa
                                # or {berkas: lagu.mp3}, a file next to this one that you may use
percakapan: subtitle            # dialogue as subtitles instead of bubbles; default balon. Also per scene
penutup: ../../penutup/naskah.yaml   # optional: a closing shared by a series, see below
adegan: [...]
```

Voice services, their settings and prices: `suara.md`.

**`penutup`** names another scene file whose finished video is joined behind the last scene as it is: rendered once with `cerita.py render`, never again for an episode. It has its own voices, music and level, and holds nothing that belongs to one episode (no part number). `periksa` counts its length but does not check it: run `periksa` on the closing itself, once. After changing the closing, render it, then every episode that should carry the new one.

Give every video its own `gaya`, `tempo` and `geser` (semitones up or down), so they do not share a soundtrack.

## 2. A scene

| Key | Meaning |
|---|---|
| `id` | short name; used by `--adegan` and in file names |
| `latar` | `kamar`, or `{nama: kamar, waktu: malam}` with that background's options |
| `awal`, `akhir` | silence before the first and after the last line, in seconds (default 0.3 and 0.8) |
| `durasi` | fixed length; only for a scene with no lines |
| `kamera` | `zoom`, `x`, `y`: the world point in the middle of the frame. Default 1, 960, 540 |
| `naskah` | the lines, section 3. The voices set the scene's length |
| `isi` | characters and properties, drawn in this order, later ones in front |
| `transisi` | `{masuk: kelopak, keluar: gelap}`: eyelids or a fade |
| `efek_suara` | section 6 |
| `musik` | `normal`, `pelan` (no melody), `pembuka` (sparse, before the beat starts), `mati` |
| `subtitle` | `tidak` when large text already says the line. In 9:16 the word being spoken turns yellow; `polos` switches that off |
| `tegak` | changes for 9:16, section 7 |
| `catatan` | anything for the reader; ignored |

A cut inside a scene is simply the next scene, with the same `latar` and another `kamera`.

## 3. Lines

```yaml
naskah:
  - narasi: Kamu lihat kalender di dinding.
    emosi: penasaran
    jeda: 1.2
  - dialog: Udah makan, Nak?
    oleh: ibu
    emosi: hangat
```

One entry is one sentence, or two that share a feeling. Every entry has an `emosi`: datar, tenang, hangat, senang, semangat, bercanda, penasaran, kaget, bingung, takut, sedih, haru, marah, tegas, bisik.

| Key | Meaning |
|---|---|
| `jeda` | pause after it, default 0.25 |
| `ucap` | what the voice reads when it differs from the text: `ucap: Juli, dua ribu delapan` |
| `teks` | what the subtitle or bubble shows, when it differs |
| `potong` | subtitle captions change at the pauses of the voice; when one still comes at the wrong word, give the seconds into the line at which each caption after the first starts: `potong: [0.9, 2.5]` |
| `id` | default b1, b2, ... in order |
| `mulai` | a cue: takes the line out of the queue and places it there, over other lines if need be |
| `suara: tidak` | bubble only. `lama` sets how long it counts as spoken |
| `mulut: diam` | no mouth movement on a silent line |
| `sampai` | when the bubble closes; default shortly after the line |
| `balon`, `ekor`, `ukuran` | bubble centre, tail tip and text size. Leave them out: the bubble sits above the speaker, wraps, and stays in the frame |

The speaker must be in `isi`. Mouths follow the actual voice.

## 4. Cues and animation

A cue is a moment, tied to the voice so nothing slips when a line is re-recorded:

| Cue | Moment |
|---|---|
| `1.5`, `awal`, `akhir` | seconds into the scene, its start, its end |
| `b2`, `b2.akhir`, `b2@45%` | start, end, or a point within line b2 |
| `b2.akhir+0.15`, `akhir-0.8` | any of these with an offset |
| `"+0.4"` | that long after the previous key, inside an animated value |

Prefer cues on lines. Plain seconds are for the first moments of a scene.

Any value can be a map from cue to value. Numbers glide, everything else switches:

```yaml
zoom: {0: 1.0, akhir: 1.16}
posisi: {b2: [120, 1010], "+0.8": [470, 1010]}
ekspresi: {0: tidur, b1.akhir: kaget}
putar: {b2: -1.42, "+0.6": [0, memantul]}      # memantul overshoots, lurus is constant speed
```

A value holds before its first key and after its last. Keys go in time order.

## 5. Characters and properties

Both take: `id` (needed when the same thing appears twice), `posisi`, `skala`, `putar` (radians), `alfa`, `muncul`, `hilang` (cues), `cara_muncul` (`langsung` `pop` `pudar` `naik`), `cara_hilang` (`langsung` `pop` `pudar` `meletus`), `klip` (`[x, y, w, h, radius]`), `lapis`, `gerak`, and `nempel: ibu.tangan_kanan` (also `tangan_kiri`, `mulut`, `atas`) to follow a character listed earlier.

```yaml
- karakter: raka
  varian: anak
  posisi: [610, 905]            # the hip
  skala: 1.62
  hadap: kiri                   # depan | kiri | belakang; animate it to turn around
  ekspresi: {0: senang, b2: ragu}
  lirik: [0.8, 0]               # where the eyes point, -1 to 1
  gerak: [{nama: cerita, sampai: b1.akhir}, goyang_kepala]
- {properti: jam_meja, posisi: [270, 672], jam: "02:13"}
```

- `ekspresi`: netral, senyum, senang, tawa, kaget, tidur, ngantuk, curiga, marah, sedih, ragu, haru, lega. Override one part with `mata` (buka lebar tutup senang basah), `mulut` (datar o senyum gemetar tawa), `alis` (above 0 angry, below 0 worried), `kelopak`, `air_mata` (0 to 1).
- `tangan: [[x, y], [x, y]]`: hands from the base of the neck, left then right, in the character's own size. Neck to hip is the character's T; the head's centre is at y -86. `tangan_depan: ya` draws them over the face.
- `miring` tilts the head, `kepala` shifts it, `kaki: tidak` leaves the legs out.
- `gerak`: a name, or `{nama, mulai, sampai, halus}` plus the move's options. Several can run together.
- A property's options are in its `.md`. Blinking and breathing are automatic.

## 6. Sound effects

`{nama: pop, mulai: b2, keras: 0.35}`. Available: `pop` (`nada`), `whoosh`, `detak`, `lembar_kalender` (`jumlah`), `jago`, `kertas_geser` (folded paper in a small case), `ting` (lift bell); and `jangkrik`, `masak`, which fill the stretch from `mulai` to `sampai`. A `mulai` below 0 starts before the cut.

## 7. 9:16

The same scene is seen through a narrower window: at zoom 1 it shows x 490-1430 and about y -295 to 1375, with subtitles at about y 940. `tegak` replaces values for this format only:

```yaml
tegak:
  kamera: {x: 960}
  isi:
    raka: {posisi: [715, 925], skala: 1.4}
    doni: {posisi: [1215, 910], skala: 1.4}
  naskah:
    b3: {balon: null, ekor: null}     # back to automatic
```

Two people fit side by side at x 715 and 1215, `skala` 1.4.

**A conversation in a short vertical story** (`naskah.md` §11): `percakapan: subtitle`, because bubbles cover the heads in a close shot. First both people, then a cut to whoever speaks, large, for each line that matters. A cut is two keys .001 apart:

```yaml
kamera:                          # b1 is said by the one at x 715, b2 by the one at 1215
  zoom: {0: 1.0, b1@35%: 1.0, b1@35%+0.001: 1.55, b2-0.1: 1.6, b2-0.099: 1.55, akhir: 1.65}
  x: {0: 960, b1@35%: 960, b1@35%+0.001: 715, b2-0.1: 715, b2-0.099: 1215}
  y: {0: 540, b1@35%: 540, b1@35%+0.001: 640}
```

- A new picture every 3 to 5 seconds, never more than 10 on one. A laugh or a shock gets the face of the one who hears it, held for the `jeda`.
- A spoken number, name or verdict appears as one property (`label`, a price tag, a phone screen), always the same one, at the word: `muncul: b1@60%`. Keep it in the upper third, clear of faces and subtitles.
- Within a shot the camera creeps (`zoom` +0.05 to +0.1). A cut to the same size and place looks like a mistake: change one of them clearly.

## 8. Adding to the kit

Write `nama.py` and `nama.md` into `kit_<jenis>/` in the folder that `cerita.py kit` names on its first line (every video), or next to the scene file (this video only). A part next to the scene file overrides one of the same name. Never save parts inside the plugin.

Draw with `from engine.gambar import *` in the existing style: flat colours, rounded shapes, one darker shade for shadow, no outlines, no gradients except in skies and light. Copy the closest existing part and change it. The contracts:

| Kit | The `.py` defines |
|---|---|
| `kit_property` | `OPSI` (options and defaults), `gambar(c, t, o)`: origin at `posisi`, `t` seconds since `muncul`, `o["_t"]` scene time |
| `kit_latar` | `OPSI`, `lapis(o)`: list of `dict(gambar=fn, paralaks=1, blur=0)`, back to front. Fill with `penuh()` and extend walls and floors to y -700 and 1900, which 9:16 needs |
| `kit_move` | `OPSI`, `gerak(p, t, u, o)`: changes the pose `p` in place, scaled by `u` (0 to 1). Size hand positions by `p["ciri"]["w"]` and `["T"]` so it fits every body |
| `kit_karakter` | `VARIAN` (name to a dict: `kulit bayang baju baju2 celana T w kaki`, `rambut(c, belakang)`, optionally `motif(c, belakang)`, `sanggul(c)`, `dewasa`, `gaun`, `bulu_mata`), `SUARA` (settings per service) |

The first line of the `.md` after the title is what `cerita.py kit` shows. For a character also write personality, age, way of speaking and voice.
