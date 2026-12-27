# Series, and learning from the user's revisions

Read this when a story has more than one episode, and in step 5b of every video. Two terms:

- **Series folder:** the folder that holds `alur.md`. It usually holds the story's kit too; then `STORY_VIDEO_KIT` points at it.
- **Approved:** the user said yes to this script. The critic's approval is not that.

```
<series folder>/
  alur.md            the plan: spine, rules of the world, one row per episode, decisions the user made
  kanon.md           what approved episodes have fixed (section 4)
  episode/NN-slug/   one video folder: naskah.yaml, versi/, revisi.md
selera.md            what this user wants from a script (section 3)
```

`selera.md` sits in the folder that `cerita.py kit` names on its first line, so a single video has one too. Files that do not exist yet are created at the first approval.

## 1. Before writing an episode

Read, in this order: `selera.md`; in `alur.md` the spine, the rules and the rows from two episodes back to two ahead; all of `kanon.md`; the last two approved scripts in full (`cerita.py baca`), for voice and rhythm. An episode that this one pays off is read in full as well.

Then write down, in the script's top comment, which `kanon.md` lines and which plants or payoffs this episode uses. Where `alur.md` and `kanon.md` disagree, `kanon.md` wins: it is what viewers have seen.

Episodes share cast, places and voice. Opening, structure and ending still differ; `cerita.py mirip` compares with the other episodes too.

## 2. While the user revises

- The main thread adds every remark the user makes on the script to `revisi.md`, word for word, with the round and the line it is about. Praise too: "ini bagus" is a rule in the making.
- Before the first change after the user has seen a script, the director copies it to `versi/1.yaml`, before the next round to `versi/2.yaml`, and so on. Changes the critic asked for before the user saw anything are not versions.

## 3. After approval: what to learn (step 5b)

Compare `versi/1.yaml` with the approved `naskah.yaml`, next to `revisi.md`. For each remark: what the user said, what changed, and the reason one level below it. "Kepanjangan" on three narrator lines is about narration that explains the picture, not about length.

**A proposal contains:** (1) the rule as an instruction a writer can follow and a critic can check, (2) the user's words and the episode, (3) one line before and after, (4) its scope: `seri ini`, `semua video`, or `agent`, (5) the older rule it replaces, if any.

- At most 5, strongest first. A remark about one word or one fact is listed under "Sekali saja", not made a rule. It becomes one when it comes back or the user said it in general terms.
- A remark that contradicts a rule in `selera.md`: propose the new wording of that rule, never a second rule beside it.
- No remarks: say "tidak ada aturan baru". A silent yes proves nothing about taste.
- `agent` is for a fault that any user's video would have: a step skipped, a guide that misled. Name the plugin file and the sentence. It is a suggestion; nothing in the plugin changes in this step.

The user picks. Only then does the main thread write the accepted rules into `selera.md`, one line each:

```
- S-4 [seri ini] Narator berhenti sebelum menjelaskan perasaan yang sudah kelihatan di gambar. (ep 1: "ini udah keliatan, ngapain diomongin")
```

At most 25 rules. At the limit, propose which two to merge. An accepted `agent` suggestion is a change to the plugin's own repository, under that repository's rules.

## 4. Canon

After approval the director adds the episode to `kanon.md`, at most 12 lines, only what is in the approved script:

- date and place in the story; ages and looks that were shown;
- who knows what now, and who was lied to;
- objects: who has them, in what state;
- rules of the world as they were stated;
- **exact words** that will come back, quoted;
- questions left open, with the episode that should answer them.

Every line starts with its episode: `ep 1 · Arga memakai arloji; tutupnya terkunci.` Changed facts get a new line; the old one stays. Before adding, look for contradictions with what is there. One found: report it, because one of two approved scripts has to change and that is the user's call.

## 5. The plan follows the scripts

In the same call, read the rows of the episodes that are not approved yet and change what the approved script made wrong, along with the tables of plants, companies and missing kit parts. List every change with its reason; the user sees the list.

Leave to the user, with a recommendation: the ending, anything under "Sudah diputuskan", adding or dropping an episode, and any change to an approved episode.
