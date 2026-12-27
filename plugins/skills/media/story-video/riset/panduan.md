# Research

The question: which videos of this kind did far better than their own channel usually does, and what might explain it? A big channel gets big numbers from anything, so raw views say little.

## 1. Look at your own results first

Read `~/.story-video/riset/performa.yaml` and earlier notes in that folder. What the user's own viewers did outweighs anything found elsewhere. No file yet: say so and go on.

## 2. Measure

```
python3 $SV/engine/cerita.py riset "<the topic in the viewer's words>" "<this kind of story>" "<the two together>"
```

Search the way a viewer of this kind of story would: "cerita horor kos", "sejarah kota tua animasi", "kisah nyata nelayan". Not every topic is a "bagaimana jika".

It needs `YOUTUBE_API_KEY` (a free YouTube Data API key). For each video it prints the views, the median views of the channel's latest uploads, and `kali`, the first divided by the second. It saves everything with links and the time it was read.

- **Outlier:** `kali` 5 or more. Between 2 and 5 is a weak signal.
- `?` means fewer than 5 uploads to compare with. Not evidence.
- Uploads mix Shorts and long videos, which get very different views. When a channel does both, say that its `kali` is unreliable.
- Three or four searches are enough. One costs 100 of the 10,000 free units a day.
- The numbers age. Re-run instead of quoting a file older than 30 days.

**No key, or the API refuses:** use web search, at most 10 searches. Write down only numbers you saw on a page, with that page's link and date. Without the channel's usual views there is no `kali`: write "not measured", never an estimate.

## 3. Read the patterns

For the 5 to 10 strongest outliers, record title, topic and opening.

The API gives titles and descriptions, **not what is said in the video**. An opening counts as data only if you read it on a page or in a transcript that you opened. Otherwise write "opening: not seen" and ask the user to watch those links if it matters.

Look for what the outliers share and ordinary videos in the same results lack: whose life changes, what is at stake, how concrete the title is, how early the twist comes. A pattern needs at least 3 videos from different channels.

## 4. Write the note

`~/.story-video/riset/<date>-<slug>.md`:

```markdown
# <topic>, <date>
## Data
| Video | Channel | Views | Usual (median) | x | Published | Length |
(title as a link; every number from the tool or a linked page)
Openings: <video>: "<first sentence>" (<where it was read>) | not seen
## Patterns
- <pattern>: seen in <links>
## Guesses
- <why it may work>; what would show it is wrong: <...>
## Not found
- <what was searched for without result>
```

Data never contains a "probably". Guesses never contain a number without a link.

## 5. Three ideas

Each idea contains: (1) a working title, (2) the kind of story, who tells it, and the angle: who, what changes, what it is really about, (3) the first sentence, (4) the turn and the ending question, (5) why it may work: the data behind it, and the guess, kept apart, (6) how it differs from the user's earlier videos and from the outliers.

The three differ in **story**, not in wording: another person at the centre, another emotion, another structure. When the topic leaves it open, also another kind of story (`naskah.md` §1). Recommend one and say why.

## Logging results

When the user gives a published link or its numbers, append to `~/.story-video/riset/performa.yaml`:

```yaml
- judul: ...
  slug: ...
  link: ...
  terbit: 2027-01-05
  sudut: one line on story and angle
  struktur: e.g. ending first, then back
  pembuka: first sentence
  angka:
    - {dibaca: 2027-01-12, tonton: ..., suka: ..., komentar: ..., bertahan_30_detik: ..., sumber: YouTube Studio, from the user}
```

Retention only exists in YouTube Studio, so the user has to supply it. One video proves nothing; draw a conclusion after about five.
