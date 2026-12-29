# kotak_video

Videos that are never shown: grey boxes with a play sign, crossed out in red when they are bad, ticked in green when somebody has looked.

- **Where:** Inside `layar` over `gelap`, `posisi: [540, 860]`, or in the `isi` of `laptop` (`sisi: depan`, `layar: isi`) with `ukuran` 44, `jarak` 54. What is in a bad video is never drawn, said or hinted at.
- **Options:** `kolom`, `baris`, `ukuran`, `jarak`; `silang`: 0 to 1, red crosses appear in a mixed order; `centang`: 0 to 1, green ticks one after the other; `tuju`: number of the box with a yellow frame (-1 none), the one being checked; `jatuh`: 0 to 1, they fall out of the picture.
- The function `kotak` draws one box: `program_hapus` uses it.
