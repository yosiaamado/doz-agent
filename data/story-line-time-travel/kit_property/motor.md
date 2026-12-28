# motor

Motorcycle seen from the side, facing right.

- **Where:** On the road in `jalan_kota` or `gang_kampung`. `posisi` is between the wheels' centres. `skala` 1.2-1.5 beside a character.
- **Options:** `jalan`: 0 to 1, turns the wheels and shakes the frame while `posisi` moves; `warna`; `hadap: kiri` turns it round; `lampu`: 0 to 1, headlight and its beam; `butut: ya`: rust and tape (Dito's motorcycle, with `warna: "#7FA3B5"`); `asap`: 0 to 1, smoke from the exhaust when it won't start, up to 2: the engine smokes too; `boncengan: ya`: a longer seat with a rail; `penunggang`: trouser colour (`"#3A3F52"`), draws the rider's leg over the frame.
- **A rider:** a character listed just before it with `kaki: tidak`, hip at 60 left of the middle and 125 above it (times the motorcycle's `skala`; mirrored for `hadap: kiri`), one hand at the handlebar, then this item with `penunggang`. At `skala` 1.6 with a rider of 1.25: hip `[x - 96, y - 200]`, `tangan: [[-70, 110], [166, 104]]`. A passenger who sits sideways: `boncengan: ya` (longer seat), the driver at `[x - 60, y - 200]`, then after the motorcycle `ibu` `varian: kebaya_duduk` and `kaki_samping`, both at `[x - 268, y - 204]`, `skala` 1.15.
- **A passenger astride (Arga behind Bang Jaka):** `boncengan: ya`, `penumpang`: his trouser colour, draws his leg. List the passenger first, then the driver, then this item; at `skala` 1.6: passenger hip `[x - 336, y - 206]`, driver `[x - 96, y - 200]`.
