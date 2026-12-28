# Thumbnail and caption

## 1. Thumbnail (step 9)

A picture file, drawn with the kit, one for each format of the video.

1. **Pick the promise:** the one question or choice that makes a stranger tap, and that the video keeps. For an episode: this episode's, not the series'.
2. **Write `thumbnail.yaml`** in the video folder: one scene without lines, `durasi: 1.0`, everything inside `layar`. It holds (a) one face, or two against each other, at least a quarter of the picture high, with one clear emotion, (b) at most one object that shows the stakes, (c) `tulisan` of at most 4 words that read in the right order from top to bottom, on two lines if needed, (d) in a series two `label`s, one under the other, always in the same place, over no face: the series' title, the larger one, and `PART n: EPISODE TITLE`. The series' title stands at the top of `timeline.md`; if there is none yet, offer the user two or three and have them pick.
3. **Keep the safe area.** 9:16: words and faces between y 300 and 1620, because profile grids crop the cover to 3:4 and the app puts buttons at the bottom and right. 16:9: nothing important in the lower right corner, where the length is shown.
4. **Draw it:** `cerita.py thumbnail thumbnail.yaml` writes `thumbnail_9x16.png` (`--format 16:9` for the other one).
5. **Look at it twice:** full size, and shrunk to 165 px wide after cropping to 3:4 for 9:16. The words still read, nothing is cut off, the emotion is still clear. Otherwise change and redraw.

## 2. Caption (step 9, with the thumbnail)

Every thumbnail the user gets, first or redrawn, comes with its caption in the same message. For TikTok, Reels and Shorts, saved in `serah.md` under "Caption" and given as a block to copy:

1. The hook in one sentence: the situation and what is at stake, in the narrator's words. The first 80 characters must work alone; the app hides the rest. The turn stays out.
2. One question the viewer answers with a word or a side ("terima atau tolak?").
3. The title. An episode: the series' title in capitals, and right under it `Part n: <episode title>`, nothing else; that it is fiction stands in the hashtags. A single video: that it is fiction, or what is reconstructed. A credit a licence asks for goes on a line of its own. Titles, description and caption leave out that the voices are made with AI; where a platform asks for that label, it is the switch in its upload screen, and the user is told so.
4. 3 to 5 hashtags: the genre, the subject, the series. No invented trends.

Under it, one pinned comment that starts the argument. For an episode it may point to the next part, without giving it away.
