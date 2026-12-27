# Scripts, revisions and series

Read this before writing, revising or judging an episode of a series, and in step 5b of every video. **Approved** here means that the user said yes; the critic's approval is not that.

```
<story folder>/
  kit_*/               the kit of this story; STORY_VIDEO_KIT points at this folder
  timeline.md          the plan, one row per episode, and at its end:
                         "Gaya": rules the user accepted for this story
                         "Sudah terjadi": what approved episodes have fixed (section 4)
  episode/NN-slug/     one video folder per episode
    script.md          the script as the user reads it, always the latest text
    revise.md          every revision the user asked for
    naskah.yaml        the same script as the engine reads it
    <title>_9x16.mp4   the finished video, one per format
```

When the story folder is in git, commit an mp4 once, after QC passed: every version stays in the history, and GitHub refuses files over 100 MB. `suara/`, `contoh/`, `hasil/` and `qc/` are remade by the engine and stay out.

A single video has `script.md` and `revise.md` in its video folder too.

## 1. Before writing an episode

Read `timeline.md`: the spine, the rules, the rows from two episodes back to two ahead, "Gaya" and "Sudah terjadi". Then the `script.md` of the last two approved episodes, for voice and rhythm, and of any episode that this one pays off. **Leave every `revise.md` closed:** what was worth keeping from it is in "Gaya" or in the agent.

Where a row and "Sudah terjadi" disagree, "Sudah terjadi" wins: it is what viewers have seen.

Episodes share cast, places and voice. Opening, structure and ending still differ; `cerita.py mirip` compares with the other episodes too.

## 2. The script and its revisions

- `cerita.py baca naskah.yaml --simpan` writes `script.md`. Run it after every change, so that the two never differ; `cerita.py cek` says when they do. If the user edited `script.md` by hand, carry their words into `naskah.yaml` first: theirs win.
- The main thread adds each remark of the user to `revise.md` before passing it on, word for word. Praise too. The director changes the script at once and completes the entry:

```
## Ronde 1
- helm.b4 · "jangan dijelasin perasaannya"
  - sebelum: Dito kecewa sekali.
  - sesudah: Mimpi Dito umurnya satu malam.
```

Changes the critic asked for do not go in `revise.md`.

## 3. After approval: upgrading the agent (step 5b)

This is what `revise.md` is for. For each remark, find the reason one level below it. "Kepanjangan" on three narrator lines is about narration that explains the picture, not about length.

**A recommendation contains:** (1) the rule as an instruction a writer can follow and a critic can check, (2) the user's words and the episode, (3) one line before and after, (4) where it belongs: `agent`, for what holds for any story, with the plugin file and section it goes in, or `cerita ini`, for "Gaya" in `timeline.md`, (5) the older rule it replaces, if any.

- At most 5, strongest first. A remark about one word, one fact or one turn of the plot is listed under "Sekali saja". It becomes a rule when it comes back or the user said it in general terms. To see whether it came back, step 5b may search the earlier `revise.md` files.
- A remark that contradicts an existing rule: propose the new wording of that rule, never a second one beside it.
- No remarks, or nothing general in them: say "tidak ada rekomendasi". A silent yes proves nothing about taste.

The user picks; the director saves none of these itself. The main thread then writes accepted rules for this story under "Gaya", one line each, at most 25:

```
- G-4 Episode ditutup omongan tokoh, bukan pertanyaan narator. (ep 2: "jangan ditutup pertanyaan terus")
```

An accepted `agent` rule is a change in the plugin's own repository, under that repository's rules. Until that version is installed, the rule also stands under "Gaya", so that the next episode already follows it.

## 4. "Sudah terjadi"

After approval the director adds the episode, at most 10 lines, only what is in the approved script: date and place; who knows what, and who was lied to; objects, who has them and in what state; rules of the world as stated; **exact words** that will come back, quoted; questions left open and the episode that should answer them.

Every line starts with its episode: `- ep 1 · Arga memakai arloji; tutupnya terkunci.` A changed fact gets a new line; the old one stays. First look for contradictions with what is there. One found: report it, because one of two approved scripts has to change and that is the user's call.

## 5. The timeline follows the scripts

In the same call, make this episode's own row match the approved script. Then change the rows of episodes that are not approved yet where the approved script made them wrong, along with the tables of plants, companies and missing kit parts. List every change with its reason; the user sees the list.

Leave to the user, with a recommendation: the ending, anything under "Sudah diputuskan", adding or dropping an episode, and any change to an approved episode.
