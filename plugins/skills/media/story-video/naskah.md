# Writing the script

For whoever writes (`story-director`) and whoever judges (`script-critic`). The script goes straight into `naskah.yaml` (`format.md` §1 to §3): every line with its `emosi`, every scene with `latar` and a `catatan` saying what we see. Camera and poses come later.

A 9:16 story under 2 minutes also follows §11, from the first idea on.

About 14 characters a second without pauses. For 9:16 aim at 9 to 11 over the whole length, so 90 seconds is 800 to 1,000 characters; more has to be sped up to fit. Check with `cerita.py baca`.

An episode of a series: `serial.md` §1 first. Rules under "Gaya" in its `timeline.md` win over this guide where the two differ.

## 1. Find the story before the sentences

**First the kind of story**, from what the topic asks for:

| Kind | What keeps people watching | Watch out for |
|---|---|---|
| "What if" | the rule of the changed world, followed to its end | listing consequences instead of living through one |
| Daily drama | a small thing two people want and don't say | a lesson at the end |
| Comedy | someone who is serious about something silly, and it gets worse | characters who laugh at their own jokes |
| Horror, mystery | what is not shown yet | explaining it; noise instead of dread |
| True story, history, biography | a choice someone had to make without knowing the outcome | a list of dates; invented quotes; every fact needs a source |
| Folk tale, fable | a rule that gets broken | retelling the version everybody knows |
| Explaining something | one person who needs to understand it now | a lecture with pictures |

A brief that names the kind wins. Mixing two is fine; one leads.

**Then who tells it:** a narrator who speaks to the viewer ("kamu"), about someone ("dia"), as the main character ("aku"), or no narrator at all, only dialogue. "Kamu" suits stories the viewer could step into; it is a choice, not the house style.

**Then these five**, in the file's top comment:

- **Siapa:** one concrete person in one concrete moment. "Penjaga palang kereta, malam terakhir sebelum pensiun", not "orang-orang kecil".
- **Yang berubah:** what happens to them, and the rule it follows.
- **Yang dikira:** what they, or the viewer, expect.
- **Yang ternyata:** the turn. It must come from the situation, and it must not be the first thing everyone thinks of.
- **Yang tersisa:** the one question or image left at the end.

If the turn can be guessed from the title, look for another one.

## 2. Choose a structure this channel hasn't just used

Run `cerita.py mirip` against the earlier videos. Different shapes: straight through a day · the end first, then back · one place, time jumps · one conversation that slowly gives something away · two lives side by side · a countdown · the same moment twice, the second time knowing more. The mix of narration and dialogue, the places, the cast and the ending should shift too.

## 3. The first 5 seconds

The first sentence already contains the strange thing, or something wrong that has to be explained. No greeting, no channel name, no "pernah nggak sih kamu membayangkan", no explaining what the video will do.

- Weak: "Halo semuanya, kali ini kita akan membahas ..."
- Weak: "Pernahkah kamu membayangkan ...?"
- Works, "what if": "Pagi ini semua cermin di rumahmu telat dua detik."
- Works, true story: "Dia punya waktu sebelas menit, dan kuncinya salah."
- Works, comedy: "Pak RT menang lomba tujuh belasan. Lawannya ayam."

These show the size of a first sentence. Don't reuse them.

Every following 10 to 15 seconds opens a new small question before closing the last one.

## 4. Lines people would really say

- Read it aloud. If you need a breath in the middle, it is two sentences. Most lines have 3 to 9 words.
- "nggak", "udah", "kayak", "banget", "lah", "kok", "sih" where a person would use them. Not in every line.
- `jeda` after what has to land: 0.6 to 1.2 seconds.
- One idea per line. Show it or say it, not both: when the picture shows someone crying, the narrator does not say so.
- Numbers and brand names as they are spoken: `ucap: tiga puluh ribu`.

| Written language | Spoken |
|---|---|
| Dia merasa sangat gugup menjelang wawancara tersebut. | Dia ngecek kancing bajunya. Lagi. Yang ketiga kalinya. |
| Namun, tidak lama kemudian, sebuah masalah muncul. | Terus, ada yang ngetuk pintu. |
| Ibunya memberikan nasihat yang bijak. | "Udah makan, Nak?" |

## 5. Dialogue

At least a third of the lines belong to characters, voiced, not only bubbles. A true story with one person in it may have less, never invented quotes instead. Two people in a scene want different things. They answer past each other, interrupt, change the subject. Nobody explains the story to someone who already knows it. Each character sounds like their `.md`: cover the names and it is still clear who speaks.

The story carries the point. No character states the lesson, and neither does the narrator.

## 6. Emotion

One `emosi` per line, chosen for how it is said, not for what it is about: sad news is often said flatly. The feeling moves: three lines in a row with the same emotion need a reason. Laughter before sorrow makes both stronger.

## 7. The ending

The last line gives people something to say in the comments. Which kind depends on the story:

- a question about their own life, answerable in one sentence, with no right answer (drama, "what if");
- something left open that people will argue about (mystery, horror);
- a choice they would have made differently (true story, history);
- a last turn worth quoting (comedy).

Not "gimana menurut kalian?", not "tulis di kolom komentar ya". Stop there, with no summary after it.

## 8. Worn out

Waking up and it was all a dream · "tanpa kamu sadari" · "dan di situlah kamu sadar bahwa..." · "uang bukan segalanya" · the wise old man with the answer · a rich man who is secretly unhappy · rain when someone is sad · a list of facts dressed up as a story · a ghost that turns out to be the dead friend · "ternyata selama ini..." as the only turn. Use one only to break it.

## 9. Facts and people

Every checkable claim (year, price, law, statistic) has a source in a `catatan`, or is not in the script. No real person says or does something they did not. In a true story, say in a `catatan` which scenes are reconstructed; the description says so too. Debt, death, illness and religion: no advice stated as fact, no mocking the person it happened to.

## 10. Before handing it over

- `cerita.py baca`: length within 10% of the target?
- Cover the first line. Would you stay for the second?
- Does each scene change something? Delete one that doesn't.
- `cerita.py mirip`: no shared phrases, a different opening, structure and ending?
- In a series: every rule under "Gaya" that fits kept, and nothing against "Sudah terjadi"?
- `cerita.py baca naskah.yaml --simpan`: is `script.md` the latest text?

## 11. Short vertical stories (9:16, under 2 minutes)

From videos the user pointed to; what was measured in them, and what is only a guess, is in `riset/rujukan.md`. The **rule** below means the one thing in this story's world that differs from ours.

1. **Say the rule with something countable in the first 5 seconds**, and show it: an amount, an age, a time, a number left. One rule per video, clear without any other episode.
2. **Then set it against the main character** before second 10: what the rule makes of this person, today.
3. **Repeat the rule on 3 to 5 different people or things**, each a scene of two to four short lines, each closer to the heart than the one before: a stranger, a friend, a love, a parent. Nobody explains the rule again; from the second time on the viewer is ahead of the character and waits for the face.
4. **Let people talk.** At least half of the lines are dialogue. A question, then an answer nobody expects, in one to four words: that is where the laugh sits. The narrator only bridges time.
5. **Every number spoken is on screen** in one fixed form for the whole video (a price tag, a phone screen), at the moment it is said. Before the turn, show the collected ones together once.
6. **Put an everyday wish under it** that the viewer knows from home, usually someone else's, and small.
7. **End on the character doing or saying the thing the viewer wants to stop or answer:** pressing the button unread, asking what the viewer already knows. Then the end at once: in a series the shared closing (`penutup`, `format.md` §1), an invitation to follow in one or two short lines, no black screen with a part number.
8. **In a series** the first second carries the episode number and the title over a full picture, so the first frame works as a cover.

Give the quiet answer a `jeda` of 0.3 to 0.7 before it, on the line above, and a flat `emosi` (datar, bingung): the one who says it is not joking. Pictures for it: `format.md` §7.

Check: write each scene as "rule + who it hits" in one line. Two scenes with the same line: drop one. A scene without the rule, before the turn: drop it, or say what it sets up.

## 12. Nothing out of nowhere

A viewer who asks "kok tiba-tiba?" has left the story. For every line and action, the cause was heard or seen **before** it:

- **A new person** gets a name and what they are to the main character, in the line where they first count ("Ini Sari, teman kuliah kami. Dia yang ngatur uangnya."). A label on screen helps, but does not replace it.
- **An answer** follows an offer or a question: the seller hears what is being sold before he talks about his debts.
- **An odd action** follows the thought behind it: she says "kayak celengan?" first, then shakes the phone.
- **Knowledge** has a source: how he knows the name, the place, the date.

Check: go through the script and write "because ..." after each line, using only earlier lines. A blank, or a reason that stands only in a `catatan`, another episode or your head: add the cause, usually one short line.
