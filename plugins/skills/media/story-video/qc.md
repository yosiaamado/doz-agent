# Quality control

The measurements come first, then your eyes, then the facts. You check the finished mp4, never the intentions behind it.

## 1. Measure

```
python3 $SV/engine/cerita.py periksa <video folder>/naskah.yaml [--format 9:16]
```

It takes about half a minute to two minutes for a 60-second video. Run it once per format. It covers:

| Check | A problem when |
|---|---|
| Size, frame rate, length | not 1920x1080 (or 1080x1920) at 30 fps; length more than 0.15 s from the scene file |
| Loudness | more than 1 LUFS from -14; peak above -0.5 dBFS |
| Black picture, frozen picture, silence | 1.2 s, 2.5 s, 2 s |
| Each voice line in the finished sound | missing; more than 0.08 s off; drowned (clarity under 0.70) |
| Transcript of each line | under 80% the same as the script |
| Text over a face, text over text, text cut off | at any moment, checked 5 times a second |
| Picture against the scene file | the mp4 is older than the file |

`FAIL` lines are findings. `look`, `listen` and `fact` lines are for you to judge.

A black or silent moment that the script asks for is not a fault; say why you let it pass. On `listen`, one odd word is often the recogniser's mistake: compare how the word is spelled and how it sounds. A misheard name, number or key word is a finding.

## 2. Look

Open **every** sheet it lists. For each scene:

- **Hands and arms:** attached to the body, not through the face or a table, holding what they should hold.
- **Overlap:** two things in one spot, someone standing inside furniture, a plate in the air, a body cut off with no reason.
- **Text:** readable at phone size, inside the frame, no typing mistakes. In 9:16 the yellow word is the one being said, give or take a third of a second.
- **Speaker:** the bubble points at the one who talks; the face fits the line's `emosi`.
- **Same character:** clothes, hair, size and skin the same from scene to scene. A `look:` line lists every change of variant; the story must explain it.
- **Place:** the same room keeps its window, its time of day and its furniture.
- **Dull:** more than about 6 seconds in which nothing changes.

Something looks odd in a sheet: look at more moments before you report it, `cerita.py contoh <file> --adegan <id> --waktu 1.2,1.4,1.6`. That draws from the scene file and leaves the mp4 alone.

## 3. Picture against words

Read `cerita.py baca` next to the sheets. Does each picture show what the line says, at the moment it is said? Is something visible that the story hasn't reached yet, or that contradicts it: a smartphone in 1998, a sunset at breakfast?

In a 9:16 story under 2 minutes also (`naskah.md` §11): the first frame works as a cover · a spoken number is on screen as it is said, in the same form each time · no picture stays for more than 10 seconds · with dialogue as subtitles, the one who speaks is in the picture and their mouth moves · someone who starts here understands it.

## 4. Facts

Every `fact:` line, and every year, price, place or claim the tool missed. A checkable claim about the world needs a source: open it. Something the story made up (a character's age) needs only to be consistent. No source found: report it as unverified, not as wrong.

## 5. Decide

| | |
|---|---|
| **Must fix** | every technical or voice FAIL, text over a face, a broken body, a character who changes without reason, a wrong fact, a picture that contradicts the line |
| **Minor** | taste, small overlaps that no one sees at normal speed |

Any must-fix finding: `Recommendation: Fix scenes`, naming only the scenes that need it.

## 6. Say what nobody checked

Always in the report: whether the intonation sounds natural and carries the emotion, whether music and effects suit the mood, whether people will stay. Nobody has heard this video yet. Ask the user to listen once with headphones and once on a phone speaker.
