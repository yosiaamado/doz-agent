# panel_lift

Display above the lift door: floor number and a small digital clock.

- **Where:** `posisi: [960, -70]` in the background `lift`. For a close-up, camera `{zoom: 2, y: -70}`.
- **Options:** `lantai`: number; with cues (`{0: 19, akhir: 16}`) it passes the floors in between; `jam`: text such as "09.36", the dot blinks; `arah`: `turun` (default), `naik`, or `diam` for no arrow.
