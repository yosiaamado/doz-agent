# helm

Motorcycle helmet with a word on its forehead: DITOJEK (painted by hand) or GOJAG.

- **Where:** Held in front of the belly or lifted beside the head: `nempel: dito.tangan_kiri` with an offset, `skala` 0.8-1. Origin is where the centre of a head would be; the helmet runs from 140 above to 90 below it.
- **Options:** `tulisan`; `cat: ya`: hand-painted letters that shrink towards the end; `warna`, `gelap` (shade), `strip`, `warna_tulisan`.
- **The two helmets, in every episode:** ours `{tulisan: DITOJEK, cat: ya}` with the default colours; plain, before Dito painted it: no `tulisan`. GOJAG: `{tulisan: GOJAG, warna: "#E8743B", gelap: "#C95A26", warna_tulisan: "#FFFFFF"}`.
- **Slipping over the eyes:** `kosong: tidak` draws only the shell: on a varian without a helmet (`bang_jaka` `biasa`), `nempel: <id>.mulut`, `posisi: [0, -46]` times his `skala` sits straight, 52 lower it covers the eyes.
- **On a head:** the varian `gojag` of `bang_jaka`, `sopir` of `figuran`, `kebaya_helm` of `ibu`; they use the function `cangkang` of this file.
