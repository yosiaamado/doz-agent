# tangan

A hand with real fingers, for close-ups and for the moments when the round hands of the characters say too little.

- **Where:** On a character: `nempel: dito.tangan_kiri`, `skala` 0.55-0.65, in the character's skin colour. The character's own round hand becomes the wrist.
- **Options:** `pose`; `arah`: `kiri` (default) or `kanan`; `kulit`, `bayang`: from the character's file; `lengan`, `manset`: sleeve and cuff colours, for close-ups without a character; `lebar_lengan`: sleeve width for `punggung`, `cubit` and `telapak` (150 a shirt, 250 a gown); in `telapak` it also gives the cuff a clean edge.
- **First person:** inside `layar`, at `skala` 1.5-2.2. At most two hands, each arm leaving through the bottom or a side of the frame.

| pose | What | Origin |
|---|---|---|
| `ulur` | open hand offered for a handshake, thumb up; with the move `ulur` | the wrist |
| `telapak`, `jari` | palm behind and fingers in front of a held object: `telapak`, then the object (`arloji` at 0.75 of the hand's `skala`), then `jari`, all on one `posisi` | the object's centre |
| `pergelangan` | forearm from the left with a watch strap; add `arloji` with `tali: tidak`, same `skala` | the wrist |
| `lengan_dekat` | the character's own arm reaching towards the viewer, from `bahu` (his shoulder, measured from the origin in this item's own units); draw it before `telapak` and give `telapak` the same `bahu`, otherwise he has three arms. Lay his own arm underneath: hand just below the shoulder | the held object's centre |
| `jabat` | a handshake; `kulit2`, `bayang2` for the hand from the right | between the hands |
| `punggung` | our own hand from behind, fingers up, arm from below: with `arah: kiri` the left hand. `tekuk` 0 to 1 closes it; `tali: ya` puts the watch strap on: add `arloji` with `tali: tidak`, same `posisi`, 0.46 of the `skala`. `dalam: ya` shows the palm: with `arah` switched at the same cue the hand has turned over | the wrist |
| `cubit` | our own right hand, thumb and index holding a watch crown; arm from the lower right | between the two tips |
| `salam` | someone facing us offers a handshake: his right arm reaches out to the left of the screen, thumb on top, open palm to us. `bahu`: his shoulder from the origin, in this item's own units, about `[227, -185]` so that a forearm shows; `condong` tips the hand down (0.3) while the arm stays on the shoulder. His own arm underneath: `tangan` hand just below the shoulder | the wrist |
| `tunjuk` | pointing straight at the viewer, the finger grows towards us; on a character: `nempel: arga.tangan_kanan`, `skala` 1-1.3 | the fist's centre |
| `bekap` | a hand held flat over a mouth: `nempel: arga.mulut`, `skala` a little above the character's. Give the character's own arm on that side a hand just below the shoulder, and `lengan` the sleeve colour | the mouth |
| `sst` | index finger upright on the lips: `nempel: bang_jaka.mulut`, the character's `skala`; his own arm on that side a hand just below the shoulder, `lengan` the sleeve colour | the lips |
| `jempol` | fist with the thumb on a button | the thumb's tip |

Skins: Arga `#D99A68`/`#BC7D4E`, Dito `#A9714A`/`#8E5A38`, Pak Wira `#D8A47C`/`#BA8560`.
