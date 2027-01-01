# lengan_panjang

Long hoodie sleeves for Arga, whose drawn body has bare forearms: from episode 8 on they hide the watch.

- **Where:** Right after the character, same `posisi`, `skala` and `tangan` (copy the whole map, or the sleeve leaves the arm). It is drawn over the head: not for hands in front of a face.
- **Options:** `tarik`: `[left, right]` as we see them, 1 down to the wrist, 0 slipped to the elbow; `jam: "09.41"`: the gold watch on his left wrist (the right one as we see it), under the sleeve until that `tarik` goes below about 0.6; `sisi`: `dua`, `kiri` or `kanan`: draw only one, when the other hand is behind something; `utuh: ya`: his left arm is drawn whole, elbow outwards, for a hand raised beside the head (the body's own arm crosses the face): give the character itself `[62, 76]` for that hand; `T`, `w`: the character's (Arga 212 and 82); `warna`, `manset`, `kulit`.
- The function `siku` gives shoulder, elbow and hand for any body; `jas_kebesaran` uses it.
- **The whole dial:** `jam_atas: ya` with `tarik: [1, 0.05]`: the watch lies above the cuff on bare skin, upright, nothing over it (episode 16; before that the cuff cut it).
- **The watch is off (episode 19, from 20 November 2025, 20.05):** leave `jam` out, `tarik: [1, 0.05]`, `bekas: ya`: a pale band on the wrist.
