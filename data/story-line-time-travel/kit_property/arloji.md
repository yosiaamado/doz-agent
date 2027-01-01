# arloji

Old gold wristwatch with a small year display: the thing that sends Arga back.

- **Where:** Close-up, or on a table at `skala` 0.3. Spin it backwards with `putaran: {0: 0, akhir: [-12, lurus]}`.
- **Options:** `putaran`: turns of the minute hand, negative is back; `tahun`: display, can switch at a cue, `""` leaves it out; `nyala`: 0 to 1, blue glow.
- **Time:** `jam: "09.40"` sets the hands to that time, with the year display over them; `putaran` turns from there.
- **Recognition:** `gores: ya` adds the scratch at two o'clock on the rim. It is the same watch in every episode: set it in every close-up.
- **The back:** `balik`: 0 to 1 turns it over (`{b3: 0, "+0.4": 1}`); the back lid is locked and has a keyhole. `tali: tidak` leaves the strap out. In a hand: see `tangan`, `telapak` and `jari`.
- **Running without the time changing:** `detik`: 0 to 60, a thin second hand; step it by 1 with the sound `detak`. Below 0 (default) it has none. From 20 November 2025, 09.41, the watch runs (episode 19).
