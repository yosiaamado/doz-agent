# papan_hitung

Score board fixed on the screen: what is being counted, how far we are, and one red cross per refusal.

- **Where:** Inside `layar`, at the same `posisi` in every scene it runs through: `[770, 186]` in 9:16, right of `pojok` and above every face. List it after everything it must stay in front of.
- **Options:** `judul`, `angka` (both switch at a cue: `{0: "0/1", b1.akhir: "+1"}`); `silang`: number of crosses; `tolak`: 0 to 1, shakes and turns red: `{b4: 0, "+0.05": 1, "+0.6": 0}`; `nyala`: 0 to 1, grows; `basah`: 0 to 1, rain drips from it; `warna` (board), `warna2` (number).
- **Two boards side by side:** `lebar: 270`, first at `[590, 186]`, second at `[880, 186]` with its own `warna` (episode 3: TERJUAL in the default blue, BOHONG in `"#A8322C"` with `warna2: "#FFFFFF"`). The number shrinks to fit.
