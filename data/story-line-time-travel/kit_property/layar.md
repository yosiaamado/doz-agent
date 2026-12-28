# layar

A group that stays on the screen whatever the camera does: hands, phone and light seen in first person.

- **Where:** Put the items in `isi`; their `posisi` is in screen pixels of a 1080x1920 frame, x to the right, y down (centre `[540, 960]`). In 16:9 the same frame sits in the middle.
- **Options:** `goyang`: how far the whole group sways, in pixels (4-8 is a person breathing); `laju`: speed of the sway.
- Children take cues, `muncul`, `hilang` and `putar` like any other item, but not `nempel`.
