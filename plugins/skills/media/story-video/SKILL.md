---
name: story-video
description: Use when the user wants an animated story video in Indonesian from any topic (fiction, true story, history, comedy, horror, "what if", folk tale), a 2D narrated cartoon with dialogue for YouTube, Shorts or Reels, or wants such a script judged, a scene redone, or a finished one checked ("bikin video cerita", "video animasi"). Don't use for filming a web app (demo-video).
---

# Story Video

One topic, of any kind, becomes one Indonesian story video: flat 2D animation, characters who talk to each other, usually a narrator, music, effects, text. The topic decides the kind of story, who tells it, the cast and the mood (`naskah.md` §1); nothing carries over from the last video by default. Success is a viewer who stays and comments, not a file that renders.

A video is one data file, `naskah.yaml`; the engine draws it. **`$SV`** below means this skill's folder; run the engine as `python3 $SV/engine/cerita.py <command>` (`--help` lists them). Work lives outside the plugin, in **`~/.story-video/`** (`$STORY_VIDEO_HOME` overrides it):

```
~/.story-video/
  riset/            research notes, performa.yaml (how published videos did)
  video/<slug>/     naskah.yaml, script.md, revise.md, the finished mp4, thumbnail.yaml, thumbnail_*.png, serah.md, suara/, contoh/, hasil/ (clips), qc/
  kit_*/            the kit, unless it lives elsewhere
```

**The kit** (`kit_karakter`, `kit_latar`, `kit_property`, `kit_move`: one `.py` and one `.md` per part) is the user's and is not in this plugin. A session-start hook looks for it and prints `story-video kit: <folder>`: in `$STORY_VIDEO_KIT`, a `story-video-kit` folder in or next to the project, then `~/.story-video`. `cerita.py kit` lists what was found and where new parts are saved. If the hook named a folder that the engine doesn't see, put `STORY_VIDEO_KIT=<folder>` before the command.

A story in episodes has a **story folder** of its own, with the kit, `timeline.md` and one folder per episode: `serial.md`. Look for a `timeline.md` in the project before starting an episode.

In a cloud session `~/.story-video` disappears with the session. A kit in its own repository, cloned next to the project, survives it. Send finished files to the user, and offer to commit what they want to keep.

## Who does what

| Role | Agent | Never |
|---|---|---|
| Research, ideas, script, production | `story-director` | judges its own work |
| Judges the script | `script-critic` | writes or rewrites lines |
| Checks the finished video | `video-qc` | changes a scene, a kit part or the mp4 |

You, the main thread, dispatch them, carry reports between them, and ask the user. The agents cannot talk to the user or to each other.

**A brief contains:** (1) the step below by name, (2) the full paths of this skill's folder and the video folder, (3) topic, length and format, (4) the user's own words that matter, copied, (5) the report it must answer, as a file path or pasted, (6) the kit folder, (7) what the user has agreed to: installs, voice service, amount of money, (8) the story folder and the episode number, if it is a series.

## Workflow

Steps 2, 5 and 9 are full stops. Do not go past them on your own, however good the draft is. "Pilihin aja" from the user counts as an answer to step 2; it does not cover step 5.

For an episode whose row in an approved `timeline.md` says what happens, steps 1 and 2 are done: start at step 3.

1. **Riset** · `story-director`. First run `cerita.py siapkan`. If something is missing, ask the user once, with the sizes it prints, then `siapkan --pasang`. If `cerita.py kit` finds nothing, ask in the same question where the kit is; without one, every character and place has to be drawn from nothing (`format.md` §8). The research method is in `riset/panduan.md`.
2. **3 ide** · same call as step 1. Show all three with their reasons and evidence, and which one the director recommends. **STOP: the user picks.**
3. **Naskah** · `story-director` writes `naskah.yaml` following `naskah.md`, and saves `script.md` next to it.
4. **Kritik** · `script-critic`, a fresh call, with only the video folder and the topic, plus the story folder for an episode. Leave out the director's reasoning: the critic must meet the script as a viewer does.
5. **Revisi** · `story-director` answers the findings, then a fresh `script-critic` looks again. **At most 2 rounds**; stop earlier on `Decision: Approve`. Then show the user the full text (`cerita.py baca`), the critic's open findings, the estimated length and the voice service. **STOP: the user approves.** Changes they ask for are not a round: copy their words into `revise.md`, have `script.md` updated at once, and show it again (`serial.md` §2).
   **5b. Rekomendasi** · right after that yes, `story-director`, following `serial.md` §3 to §5: recommended upgrades of the agent from `revise.md`, if there are any, and for a series `timeline.md` brought up to date. Show both; carry out the upgrades the user accepts. Production need not wait for the answer.
6. **Suara** · `story-director`. Voices come first because their length sets the scenes. A paid service needs a yes for this amount: `suara.md`.
7. **Gambar** · same call. Stills for every scene, looked at and fixed, then the full render. A second format is rendered here too, if the user wants it.
8. **QC** · `video-qc`, a fresh call, with the video folder and the formats. On `Recommendation: Fix scenes`, send the findings to `story-director`, which re-renders only those scenes, then run `video-qc` again on the new file. After 2 failed rounds, stop and show the user what is left.
9. **Serah** · `story-director` draws the thumbnail (`sampul.md` §1) and writes `serah.md`: 3 titles, description, caption (`sampul.md` §2). Give the user the video, the thumbnail picture with the caption under it as text ready to copy, those, the QC result, and what QC could not check. **STOP: the user approves the video.** Changes go back to step 5 (words) or 7 (pictures).
10. **Terbit** · if the changes touched what the caption promises, give the new caption. When the video is published, ask for the link; its numbers go into `riset/performa.yaml`.

Entering halfway is fine: a script the user already has starts at step 4, "ganti adegan dapur" at step 7 followed by QC, "cek video ini" at step 8.

## Ask the user, or decide

| Ask | Decide yourself |
|---|---|
| Which idea; whether the script is right | Camera, poses, music style, effects |
| Anything that costs money, each time | Which kit parts, and drawing new ones |
| Installing packages and models | Order and number of scenes |
| Length and format, if the topic leaves it open (default 60 s, 16:9) | Wording, within the approved script |
| The kind of story, only when the topic allows two that would be very different videos; a real person, a brand, or a sensitive claim in it | Re-rendering a scene that failed QC |

Put everything foreseeable into one question.

## Rules for every step

- **No invented numbers.** A view count, price, date or statistic has a source you opened, or it is not in the report or the script. A guess is labelled as one.
- **Nothing copied**: no other creator's story, character, sentence or picture. Research gives patterns, not material.
- **Every video differs** in story, angle and structure. YouTube can stop paying channels whose videos are template-based with little variation. `cerita.py mirip` shows what a script shares with the earlier ones.
- **Keys** come from environment variables. Never write one into a file, a report or the chat.
- After approval, the words are fixed. A line that must change goes back to the user, unless only its `ucap` (pronunciation) changes.

## Files, and when to read them

| File | When |
|---|---|
| `riset/panduan.md` | step 1, and when logging results |
| `riset/rujukan.md` | step 2 for a 9:16 story: what the user's reference videos do, with numbers |
| `naskah.md` | steps 3 to 5 |
| `serial.md` | step 5b, and before writing, revising or judging an episode of a series |
| `format.md` | writing or changing a scene file |
| `kit_*/*.md` | all of them, before composing scenes (step 7); `cerita.py kit` lists them, with their folders |
| `suara.md` | step 6: services, prices, licences |
| `qc.md` | step 8 |
| `sampul.md` | step 9: thumbnail and caption |
| `contoh/satu_hari_di_2008.yaml` | once, to see a finished scene file. It shows the format, not the kind of story to tell, and it needs the user's original kit to render |
