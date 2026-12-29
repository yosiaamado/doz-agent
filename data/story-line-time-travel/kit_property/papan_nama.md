# papan_nama

A cardboard sign with a word in marker, held by two strips of tape: RUANG RAPAT on a mattress makes a meeting room.

- **Where:** On `kasur_berdiri` or a wall; `posisi` is its upper left corner, on which it swings when the other tape lets go.
- **It falls:** `lepas: 1` and `putar: {.. : 0, "+0.5": [0.42, memantul]}` first, then `posisi` down to the floor, `putar` 0, `rebah: 1` (lying flat).
- **Options:** `teks`: a line break makes a second line; `lebar`, `tinggi`; `rebah`, `lepas`: 0 to 1.
