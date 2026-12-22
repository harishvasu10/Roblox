# How long each clip lasts: Baseplate's timing

Measured 2026-12-22 IST from 12 Baseplate Shorts: the 10 most viewed of all time, plus You Won and Act NPC.
Every cut was found frame by frame and matched to the spoken words. In all, 1,609 cuts.

## The answer
**Change the clip about every 1.2 seconds, on the first word of a new phrase. That is about 51 clips a minute, or 135-140 clips in a 2:40 Short.**

| Measure | Baseplate |
|---|---|
| Average clip | 1.18 s |
| Middle value | 1.12 s |
| Usual range (8 clips in 10) | 0.7 to 1.7 s |
| Clips over 2 s | 4 in 100 |
| Longest real hold | 3.6 s (the monster's eyes all turn to the hero, Blind Spot) |
| Words under one clip | about 5 |

| Part of the Short | Average clip |
|---|---|
| Hook, 0-5 s | 1.09 s |
| 5-15 s | 1.15 s |
| 15-40 s | 1.17 s |
| Middle | 1.20 s |
| 60-85% | 1.15 s |
| Climax, up to the last 10 s | 1.26 s |
| Last 10 s | 1.09 s |

The beat hardly changes: the hook and the last 10 seconds are only a little quicker. He never slows down for a "calm" part.

| Short | Length | Average clip | Middle value | Longest |
|---|---|---|---|---|
| Stone Maker | 2:44 | 1.03 | 1.03 | 1.8 |
| One Sentence | 2:43 | 1.21 | 1.15 | 2.5 |
| Only Human | 2:43 | 1.09 | 1.04 | 2.3 |
| Shadow Tag | 2:38 | 1.34 | 1.34 | 2.7 |
| One Of Us | 2:39 | 1.28 | 1.28 | 2.5 |
| Untouchable | 2:49 | 1.17 | 1.06 | 2.6 |
| Fair Is Fair | 2:42 | 1.12 | 1.10 | 2.1 |
| Keep Walking | 2:43 | 1.25 | 1.16 | 2.8 |
| Only Monster | 2:42 | 1.14 | 1.12 | 2.0 |
| Blind Spot | 2:39 | 1.25 | 1.18 | 3.6 |
| You Won | 2:41 | 1.18 | 1.15 | 2.8 |
| Act NPC | 2:39 | 1.13 | 1.08 | 2.1 |

## Where he cuts
1. **A new sentence is a new clip.** 9 sentences in 10 start on a cut.
2. **Long sentences are split at the comma or the "and / but / with / when".** 81 cuts in 100 land on the start of a sentence or a phrase.
3. **The cut lands on the word,** within 0.1 s of it 9 times in 10, not in the gap before it.
4. **Clips per sentence:**

| Words in the sentence | Clips |
|---|---|
| 1-6 | 1 |
| 7-9 | 1 or 2 |
| 10-13 | 2 |
| 14 or more | 3 |

5. **First change by about 1 s** in 10 of 12 Shorts, usually right after "In this town,".
6. **The last line gets its own short clip** (0.5-1.4 s) and the video ends on it.

## What changes at a cut (seen on the frame sheets, not counted)
- Montage lines: a new place or person every clip.
- Scenes: the same set, but a new size, angle or person: wide, then face, then the other person, then a detail. Many clips reuse one set.
- Two clips in a row are never the same framing.
- Holds of 2 s or more have one big thing moving: a crowd running, a monster shattering, a slow turn.

## How this fits our other rules
- SensBlox holds clips longer (about 2 s; 3.6 s in our first count). For clip length, use Baseplate. For how the camera moves inside a clip, keep the SensBlox rules.
- Every clip still acts out the words under it, with the main subject in the center.

## How good is the planner?
`plan_core.js` gets only the words and their times. It was tuned on 7 of the Shorts and tested on the other 5: 82% of the cuts it chose
were within 0.2 s of a real Baseplate cut, and it found 84% of his cuts. Cutting at a fixed interval matched 34%.
After that test we added two rules of our own: every script line starts a new clip, and a very short line may have a clip under 0.45 s.

## Limits of the measurement
- About 1 in 25 clips was left out of the averages because the browser skipped frames there.
- Very fast whip moves and slow fades can be missed, so the true average may be slightly shorter.
