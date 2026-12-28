# story-line-time-travel

Kit gambar untuk skill `story-video`, khusus cerita ini.

**Inti cerita:** seseorang time travel ke 10 tahun lalu, ke tahun 2015, saat dia baru lulus kuliah IT. Dengan ingatan dari masa depan, dia membangun perusahaan-perusahaan yang terkenal di masa sekarang.

![Isi kit](pamer/kit.jpg)

## Cara pakai

Kit ini tidak ketemu otomatis oleh plugin. Tunjuk foldernya dulu, dari akar repo:

```bash
export STORY_VIDEO_KIT="$PWD/data/story-line-time-travel"
```

```bash
python3 plugins/skills/media/story-video/engine/cerita.py kit
```

Atau bilang ke Claude: "bikin video cerita, kit-nya di `data/story-line-time-travel`".

## Isi

| Folder | Part |
|---|---|
| `kit_karakter/` | `arga` (tokoh utama: `tua` 2025, `lulusan`, `wisuda`, `bos`), `dito` (teman, programmer), `sari` (co-founder), `pak_wira` (investor), `bang_jaka` (tukang ojek), `ibu`*, `narator`* |
| `kit_latar/` | `kantor_2025`, `lorong_waktu`, `kamar_kos`, `aula_wisuda`, `warkop`, `garasi`, `jalan_kota`, `ruang_rapat`, `panggung_peluncuran`, `kantor_startup`, `gang_kampung`* |
| `kit_property/` | waktu: `portal`, `arloji`, `kalender`*, `buku_catatan` · kuliah dan kerja: `ijazah`, `topi_wisuda`, `surat`, `laptop`, `meja`, `kopi`, `papan_tulis` · perusahaan: `logo`, `ponsel`, `motor`, `grafik`, `angka`, `uang`, `koran`, `konfeti` · umum: `tulisan`*, `bayangan`*, `cahaya`*, `gelembung_pikir`*, `panah_naik`* |
| `kit_move/` | `ngetik`, `tunjuk`, `sorak`, `mikir`, `main_ponsel`, `tersedot`, `angguk`, `cerita`*, `gemetar`*, `goyang_kepala`*, `ketawa`*, `langkah`*, `melayang`*, `cubit_pipi`* |

\* disalin dari kit awal plugin (3.17.0). Tiap part punya `.md` berisi pilihan dan posisinya.

## Susunan folder

```
kit_karakter/ kit_latar/ kit_property/ kit_move/
timeline.md          rencana 30 episode, gaya yang disetujui, dan yang sudah terjadi di cerita
riset.md             sumber fakta
episode/NN-judul/    dibuat saat episodenya mulai ditulis
  script.md          naskah versi terbaru
  revise.md          semua revisi kamu, bahan rekomendasi upgrade agent
  naskah.yaml        naskah yang sama untuk mesin gambar
  Judul_9x16.mp4     video jadi, tidak masuk git; dikirim ke user
```

`pamer/naskah.yaml` memajang part-part itu. Itu bukan episode dan bukan naskah.

## Yang belum diputuskan

- **Nama perusahaan.** `logo` sengaja memakai bentuk dan nama karangan, bukan logo asli.
- Nama dan sifat tokoh masih usulan.
- Semua tahun dan angka di `buku_catatan`, `grafik` dan `warkop` cuma contoh. Cek sumbernya sebelum masuk naskah.
