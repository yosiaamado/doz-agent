# jalan_kota

City street with towers, lamps and an optional billboard.

Use for ojek rides, seeing the city change, walking and thinking.

- `waktu`: `siang`, `sore`, `malam` or `hujan` (grey sky, wet road; add the property `hujan`). `tahun`: from 2020 the towers are taller and a train line appears, so 2015 and 2025 can be cut against each other.
- `reklame`: billboard text (line breaks allowed) at x 1060-1620, y 250-510; `warna`: its colour. Pavement at y 800, road from 880.
- **People standing (9:16):** `trotoar: 220` makes the pavement y 800-1020 and the road starts below it. At `skala` 1.25 feet stand at y 985: hip `[x, 722]` for `arga` and `[x, 738]` for the other adults. A `motor` at `skala` 1.6 stands on the road in front of them at y 1040.
- `ruko`: a row of shops and trees behind the pavement; 0 (default) is none, 1, 2, 3 ... are different corners of the city. Same place, same number. `basah: ya`: puddles after the rain.
