# ibu

Ibu, Raka's mother in her early thirties: warmth, and the emotional turn of a story.

- **Personality:** notices everything, asks about small things (eating, sleeping) when she means big ones. Doesn't lecture.
- **Age:** 32.
- **Speaks:** soft and unhurried, ends with "Nak" or "ya": "Udah makan, Nak?", "Pelan-pelan aja, ya."
- **Voice:** Gemini `Vindemiatrix`. Direction, always the same words: "a warm Indonesian mother around fifty, soft but not slow, gently teasing". Reference pitch (median): 170-200 Hz (episodes 2, 3, 7).

| varian | Look | Size (T) |
|---|---|---|
| `duduk` (default) | flowered red dress; behind a table or seen from afar | 300 |
| `berdiri` | same dress, full length | 430 |
| `kebaya` | 2015, Arga's graduation day, about 50: grey streaks, pink kebaya, batik cloth to the ankles | 330 |
| `rumah` | the `kebaya` face at home: pink dotted blouse, plain bun. Behind a table (`kaki: tidak`), at her `mesin_jahit` | 250 |
| `rumah_berdiri` | `rumah` with legs as long as the others': for standing at a table when the floor shows under it | 250 |
| `kebaya_helm` | the same, with a GOJAG helmet, standing | 330 |
| `kebaya_duduk` | the same with the helmet, sitting: `kaki: tidak` and the property `kaki_samping` after her | 200 |

`berdiri` has short legs under the dress: set `kaki: tidak` when the frame cuts her off.

In the story with Arga she is his mother, about 50 in 2015: use the `kebaya` face (grey streaks, lines at the eyes) for her: `kebaya` when dressed up, `rumah` at home, never the two young ones. On a motorcycle she sits sideways: `motor.md`. For both `kebaya` varian give `tangan`, for example `[[-52, 170], [52, 170]]`; hanging arms look too long.
