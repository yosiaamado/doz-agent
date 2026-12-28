# gelap

Darkness over the whole frame with one or more pools of light: a dim room with one lamp.

- **Where:** After everything it should darken, before the bubbles' owner's face if that must stay bright. In world coordinates it follows the room; inside `layar` it is in screen pixels, for light from a phone in the hand.
- **Options:** `kuat`: 0 to 1, how dark outside the light; `warna`; `lampu`: list of `[x, y, radius, strength]`, measured from `posisi` (default `[0, 0]`), can be animated.
