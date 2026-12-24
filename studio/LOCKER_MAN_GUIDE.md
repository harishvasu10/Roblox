# How we made "Locker Man" (Short #8), and what to reuse

Read this before planning the camera, the monster or the corrections of a new Short.
The result was accepted on 25 December 2026. Harish wants Short #9 to use **the same camera style and the same place in the picture for the creature**.
The exact version, with the code, the camera of every picture and the commands, is in [locker_man/HOWTO_LOCKER_MAN.md](locker_man/HOWTO_LOCKER_MAN.md). Its section 10 says what to copy for Short #9.
Reuse the method and the numbers. Do not reuse the story, the school or Locker Man himself.

## 1. Where things stand in the picture

All numbers are for 1080 x 1920. Double them for 4K.

| What | Place |
|---|---|
| Free of YouTube's buttons and text ("safe box") | x 150 to 888, y 288 to 1248 |
| **Centre of the creature's head** | **on the 25% line, y 480**: half the head above the line, half below |
| Heroes' eyes | about y 620 to 710, a third of the way down |
| Captions | one word at a time, bottom of the word at y 1335 |
| The one who does the action | centred left to right |

- The creature's head is visible in **every** clip he is in. No clip with only his arms, chest or legs unless the words need it.
- Exceptions are planned one by one. Here there were two: 77, where he bends down to the hero, and 143, where he is pulled into his own chest.
- When the creature is the action (clip 143: pulled into himself), he goes to the **centre**, facing the camera.
- If his head is cut off or too high, move the camera **back** or tilt it. Do not shrink him and do not bend his neck.
- Check it with the safe-box overlay on the start, middle and end picture of every creature clip, not only the middle.

## 2. Camera style (approved: "really good, please don't change any")

- **Wide.** The person is normally 25 to 55% of the picture height, with feet and the place visible. Waist-up is the closest, and rare.
- **Takes of 2 to 4 seconds.** One camera move carries 2 to 4 voice clips in the same place. Do not cut on every line.
- **Lens:** vertical field of view 55 to 70 for clips of people, with the camera standing among things in the room.
- **Creature clips, measured in the finished film:** usually 72 degrees (68 to 77), 36 studs from the camera to his head (28 to 42), camera 5.6 studs high, tilted 4 degrees up. He is about 25 studs tall. For another size, multiply the distance by its height / 25. His head came out at y 487 as the usual value.
- **The angle changes from take to take:** low looking up at the creature, high looking down on the crowd, over a shoulder, from the side. Do not repeat a low angle several times in a row.
- **Three layers:** something near the lens, the subject, the place behind.
- **Every take is a small hook:** something already moves on the first picture, and one new thing is shown before it ends.
- Creature and victims share the picture most of the time, so his size is felt.
- On all fours he gallops, whole body in the picture, with the camera beside him.
- **No fast fly-by past faces close to the lens.** Clip 65 did that. Harish called it "unnecessary and disturbing" for retention, and it was cut.

The first version was rejected because half the shots were close and the average take was 1.1 seconds. The measured comparison with SensBlox is in [the camera book](../camera_lab/SENSBLOX_CAMERA_BOOK.md), under "Framing" and "Every take is a small hook".

## 3. Light and place

- One lamp or one moon is the source. The **moon is visible in one window only**; the other windows show trees.
- Night stays readable: faces of the kids must be visible (32, 64, 69 and 70 were too dark in the review).
- Dress the room. A bare hall looked empty.
- "Slam" must show the door **shut**, on the word.

## 4. Corrections, their cause and the fix

| Clips | What Harish saw | Cause | Fix for next time |
|---|---|---|---|
| 115 to 117 and more | Creature's feet float, he jumps | The height of one jump was carried into the clips after it | Set the height to 0 at the start of every clip; check the feet against the floor in each creature clip |
| 93, 116 | Creature flickers | One old picture was mixed in | Run `tools/checks/odd_frames.py` on the finished video |
| 129, 130 | Scream and action too slow | The planned word time was 0.63 s later than the real scream | Run `tools/checks/real_word_starts.py` on the voice **before** planning. Here the action was played 1.25 times faster |
| 19 | Counting hand too big | Hand made larger than the arm | Hand as wide as the arm, small block hand like the sister's; fingers fold one by one |
| Chain shots | Chain goes through the floor | The chain moved without checking the floor | Lowest point of every chain, claw and arm stays above the floor |
| 143 | Creature off to the side | Framed for the victims | Creature centred, front view |
| 34 onward | Creature sounds like stretching elastic | Springy sounds | Breath, bones, jaw, crawling. Never rubbery or springy |
| 65 | Disturbing | Fast pass close to the lens | Cut the clip **with** its spoken line, picture and sound together |

Small faults that stayed in the accepted film. Look for them earlier next time:
an arm without the head for about 0.2 s when he leaps in (51, 53, 60, 62, 72, 81, 92, 95, 97, 114, 121, 122); 38 and 61 are dark; a claw touches a girl for a third of a second in 143.

## 5. Voice, sound and song

- Word times from the timing tool are up to 0.6 s late after a pause, worst on shouted words (Slam!, Boo!, AAAH!). Trust the start of the sound, not the tool.
- Song: **15 dB under the voice**, same level all the way, no automatic ducking. Harish: "this is the exact loudness I want."
  - The song file was at -16 LUFS, the same as the voice. In this film's mixer the setting was -12 dB, because the voice was one channel copied to both sides. Measure the finished mix, do not trust the setting.
- Harish reads a higher number as louder. Ask "louder or quieter?" and send a copy to listen to.
- Keep the voice, effects and song as separate files. The song can then be changed in 5 to 10 minutes without making the picture again.

## 6. 4K

- Record at about 1800 x 3200 in Studio, enlarge to 2160 x 3840, draw the captions **in 4K**, and encode **once** with the graphics card at about 80 Mbps.
- Add the sound afterwards without encoding the picture again.
- Also keep a copy without music.

## 7. Order of work for the next Short

1. Voice, then `real_word_starts.py`, then the clip plan.
2. Pictures of the creature and the hero. Get a yes before animating.
3. Camera plan with the numbers above: distance, angle, lens and head position for each take.
4. **30-second sample** with the real camera. Get a yes.
5. Whole film as a quick 720p copy with clip numbers and captions, with the song already in.
6. Own check first: safe box, feet, `odd_frames.py`, things passing through each other, dark faces.
7. Collect **all** notes in one round, then fix them together. For Locker Man they came one at a time, and that cost a night.
8. 4K once, at the end.

## 8. Tools

The film's own scripts are in `locker_man/`. The most useful ones for a new creature: `tools/dump.py`, `tools/solve.py` and `tools/cam3.py` put the head on the 25% line by themselves; `tools/bodies.py`, `tools/feet.py` and `tools/chain_check.py` find bodies, feet and chains that go through things. They were copied from the finished film and not run again from here. For clip 86 use `camera/*.csv` or `src/Takes.luau`.

Two more checks, which work on any finished voice or video:

Run from `studio/tools/checks/` (needs Python with numpy, and ffmpeg):

```
python real_word_starts.py VOICE.wav WORDS.json [CLIPS.json]
python odd_frames.py VIDEO.mp4
```

`odd_frames.py` finds a single wrong picture. It does **not** find a jump where the pose stays changed, and it also lists planned blackouts, so look at every hit.

Not in this repo on purpose, because it is public: videos, voice, music, sound effects, pictures of the film and Roblox catalogue files.
