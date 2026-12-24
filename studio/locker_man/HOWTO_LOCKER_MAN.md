# How Short 8, Locker Man, was made

Finished 25 December 2026. 153 clips, 5,032 pictures, 167.73 s, 30 fps, 2160 x 3840. Made in Roblox Studio.
Places are in studs. +X is the left of the hall as seen from the front doors, the camera side is -Z, the floor is y = 0. Picture places are in pixels of 1080 x 1920.
The scripts here were copied from the finished film, not run again. Numbers marked "measured" were worked out on 25 December from the saved camera data (`dump_v3.json`) and `src/Aim.luau`.

## 1. What is in this folder

| Folder | What |
|---|---|
| `src/` | The film: `Stage` hall and light, `Places` other sets, `LockerMan` the creature, `Arms` the black arms, `Moves` his moves, `People` cast and crowd, `Clips1` 1-52, `Clips2` 53-105, `Clips3` 106-153, `Flights` camera 1-5 and 29-46, `Takes` camera of the rest, `Aim` the framing correction, `Cuts` start times, `Film` puts one picture together (`F.at(t)`) |
| `src/before_review_v3/` | Needed: `v3patch.py` always starts from these |
| `src/cast_builders/` | The older cast scripts the characters come from |
| `tools/` | Python and Blender tools. `tools/v2parts/film_takes.luau` is where the camera takes are written |
| `camera/camera_every_picture.csv` | Final camera of all 5,093 recorded pictures: place, direction, turn, tilt, roll, view angle, the correction, and where his head is |
| `camera/clips_summary.csv` | One line for each clip: final start time, camera, distance, head place, where hero, Lily, Max and the monster are |
| `camera/takes_keys.json` | The keys of the 54 takes in `Takes.luau`, before the Aim correction |
| `source/` | Cut list, final picture list, clip plan, sound cue list, caption times |
| `notes/` | The working notes. `LOCKER_MAN.md` is the most exact one |

Columns of `camera_every_picture.csv`: `old` = recorded picture number, `new` = number in the finished film (empty = cut out), `x y z` = camera, `dx dy dz` = direction, `fov` = vertical view angle, `back aturn atilt alens` = Aim correction, `man` = he is in the room as built (he may be outside the picture), `dist` = studs from camera to head, `px py` = middle of the head, `x0 y0 x1 y1` = box round the head, `ok` = whole head inside the safe box.
Small camera shakes on door slams are included. Clip 86 is taken from the final code, because the saved data was older there.

## 2. The monster framing (use this for Short 9)

The rule:
- The middle of the head sits on **y 480 of 1920**, 25 % from the top: half of the head above the line, half below.
- The whole head stays in the safe box **x 150 to 888, y 288 to 1248**. y 288 is under the phone notch, x 888 is left of the Shorts buttons.
- If any part of him is in the picture, the whole head is in the picture. Never only a claw or a leg.
- Captions sit about 65 % to 71 % down. Keep that free.
- When Lag or Lily is the subject, they go near the middle (x 540).

Measured in the finished film, 2,810 pictures of the monster clips:

| | usual (middle value) | most pictures (10 to 90 %) |
|---|---|---|
| Middle of the head, y | 487 | 475 to 563 |
| Middle of the head, x | 653 | 366 to 729 |
| Camera to head | 36 studs | 28 to 42 |
| Camera height | 5.6 studs | 1 to 24 |
| Vertical view angle | 72 degrees | 68 to 77 |
| Tilt (plus = up) | +4 degrees | -21 to +17 |
| Extra step back from Aim | 10 studs | 3 to 18 |

2,280 of the 2,810 pictures are within 40 pixels of y 480.

How it is worked out in the code:
1. `tools/dump.py` plays the film with the correction off (`K.noaim = true`) and saves camera, head, jaw and faces of every picture in `dump_v3.json`.
2. `tools/cam3.py` holds the camera maths and the safe box (`X0, X1, Y0, Y1 = 150, 888, 288, 1248`). `corners()` gives the 16 corners of skull and jaw, `px()` turns a place into pixels, `box()` gives the box of the head, `ok()` tests it.
3. `tools/solve.py` searches for every third picture: steps back of 0 to 30 studs along the same line of sight, then a small turn and tilt, and a lens up to 10 degrees wider. A head above y 480 costs more than one below. It picks the smoothest path through the good answers, smooths it, and repairs pictures that still miss.
4. It writes `src/Aim.luau`: `[picture] = {step back, turn, tilt, wider lens}`. `view()` in `src/Flights.luau` adds this to the camera.
5. `tools/takes_list.py` says which clips must show his head (`HEAD`), where the number must be readable (`DIAL`: 5, 44, 52, 79, 96, 105, 120, 123, 127) and where he hangs low on purpose (`LOWOK`).
6. `tools/slide.py`: in kids' clips where only a leg or claw would show, he leaps up out of the picture in 9 pictures, then is hidden.
7. `tools/center.py`: clips 141 to 143, turns the camera so that his body comes to x 540.

Order of the fixes: **go wider on the same angle first, then tilt, then a wider lens only where a wall stops the way back.** The camera may go back to x -35.2 to 38.6, z -77.5 to 14.2, y 1.0 to 30.6 (`ROOM` in `solve.py`).

Planned exceptions:
- **Clip 77**: he bends down to Lag and Lily. The middle of his head goes down to y 787. The whole head stays in the box.
- **Clip 143**: he is pulled into his own chest. The head goes down to y 815 and leaves the box in 16 pictures (old 4771 to 4786), because he is folded into the locker.
- A little low for a few pictures (y 604 to 678): 1, 2, 38, 54, 59, 69, 80, 90, 113, 141, 142.

## 3. Where everybody stands

- He is 1.7 times his built size (`LM.SCALE = 1.7`). Standing he is about 25 studs, the hero is 5. His feet are near x 0, z 0; his head is about y 20 to 23 when he stands, z -2 to -7.
- Lag: x 1.9, z -14.4. Lily: x -2.7, z -14.4 (`K.HX, K.LX, K.HZ` in `Clips1.luau`). They look at him, so their backs are to the camera; turn 180 = to the back wall.
- Lag and Lily are at least 4.6 studs apart, middle to middle (`apart()` in `v3c.py`).
- Crowd: 300 places, `K.ROWS` in `Film.luau`, x -35 to 35, z -66 to 6, steps 3.95 x 2.75, with an empty ellipse round him (17 x 16.5 studs) and a gap round Lag and Lily.
- Nobody stands closer than 5.5 studs to the camera, or in front of it within 9 studs (`far` makes that larger).

Camera and places in the main clips, measured. Camera is x y z at the first and last picture; the rest is the middle of the clip.

| Clip | Camera start | Camera end | Height | Tilt | View | To head | Head y | Monster head | Lag head | Lily head |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -27.9 1.1 2.5 | -29.0 1.4 12.3 | 1.0 | 23.9 | 70.6 | 29.1 | 500 | -7.4 20.1 7.3 |  |  |
| 36 | 9.0 1.2 -35.4 | -2.8 2.0 -36.6 | 1.5 | 14.3 | 68.0 | 34.3 | 502 | -2.1 19.1 -7.4 | 2.0 5.0 -14.9 | -2.7 4.0 -14.7 |
| 44 | 28.2 23.3 0.9 | 18.0 11.4 -35.9 | 15.3 | -8.3 | 75.9 | 37.2 | 473 | -3.3 23.1 -6.5 | 2.0 4.9 -14.6 | -2.7 4.0 -14.5 |
| 52 | -23.4 18.2 -34.6 | -26.3 20.9 -1.6 | 17.1 | -9.0 | 71.8 | 32.7 | 499 | -4.2 22.9 -6.2 | 2.0 5.0 -14.2 | -2.7 4.0 -14.4 |
| 77 | 1.5 1.9 -43.9 | 0.5 3.1 -42.1 | 2.3 | -1.8 | 70.4 | 30.2 | 619 | -1.9 5.5 -12.9 | 2.8 5.0 -23.1 | -2.7 4.0 -23.7 |
| 79 | -17.0 6.1 -41.0 | -14.9 5.2 -38.0 | 5.7 | -3.9 | 66.7 | 40.7 | 485 | -2.1 15.6 -2.1 | -3.5 4.9 -15.7 | 2.9 4.0 -17.7 |
| 86 | 6.8 10.6 -8.6 | 1.2 10.8 -9.0 | 10.7 | -15.3 | 67.0 |  |  |  | 5.0 5.0 2.2 | 1.4 4.0 2.6 |
| 87 | -10.6 9.5 -40.6 | -6.7 9.2 -44.7 | 9.3 | 0.8 | 73.0 | 39.3 | 484 | -4.2 22.9 -6.2 | 2.0 4.9 -14.5 | -2.7 4.0 -14.4 |
| 96 | -26.6 12.9 -32.0 | -29.3 10.9 -4.4 | 12.7 | -13.5 | 71.6 | 37.5 | 503 | -2.2 15.7 -2.5 | 2.2 5.0 -17.8 | -2.5 3.1 -18.1 |
| 113 | -29.9 5.7 -12.4 | -35.2 7.9 -12.5 | 5.6 | -16.6 | 64.8 | 30.0 | 591 | 0.0 3.7 -10.8 | 0.1 4.9 -14.5 |  |
| 120 | -23.1 16.9 -30.7 | -31.8 12.7 -14.9 | 16.0 | -5.3 | 70.2 | 31.4 | 482 | -3.3 23.1 -6.5 | 0.1 5.0 -17.0 |  |
| 130 | 0.9 4.0 -35.0 | 0.0 6.5 -44.7 | 5.2 | 7.1 | 73.7 | 38.8 | 486 | -3.1 22.6 -5.6 | -0.1 4.6 -16.6 |  |
| 143 | 22.7 12.6 -36.7 | 8.7 7.1 -21.0 | 8.8 | -5.6 | 69.1 | 43.4 | 643 | -2.8 14.4 -4.5 | -5.1 4.9 -15.5 | -9.7 4.0 -15.5 |
| 146 | 0.6 5.0 -5.0 | 3.7 5.2 -5.2 | 5.1 | -15.5 | 64.9 |  |  |  | 4.2 0.9 -15.3 | 2.0 3.5 -15.4 |
| 151 | -3.0 4.4 -31.0 | 1.5 4.3 -30.0 | 4.3 | -2.6 | 60.8 |  |  |  | -0.2 5.0 -19.9 | -5.8 4.0 -18.9 |

All 153 clips are in `camera/clips_summary.csv`.

## 4. The camera takes

One camera flies through several clips; it does not cut on every clip. A key is `{second, camera place, look-at point, view angle, roll}` and the curve through the keys is smooth (`val()` in `Flights.luau`). Roll stays between -4 and 4 degrees. `q(n, f)` = the second at part f of clip n.

| Kind | Clips | Final numbers, with the Aim correction |
|---|---|---|
| Chase beside him, then he rears up | 1-2 | 2.8 s, 24 studs/s, height 1 to 13, view angle 70 to 74 |
| Low, creeping along the floor | 4-5 | 3.1 s, 6 studs/s, height 1 to 1, view angle 70 to 75 |
| Fly in through the front doors over the crowd | 29-30 | 2.4 s, 39 studs/s, height 6 to 13, view angle 68 to 70 |
| Down from the lamp to Lag and Lily, he is behind them | 33-34 | 3.0 s, 14 studs/s, height 1 to 19, view angle 68 to 75 |
| Up his body, then sideways past the kids | 35-37 | 4.0 s, 9 studs/s, height 1 to 5, view angle 68 to 68 |
| High over the shoulders, down to his face | 38-40 | 3.1 s, 27 studs/s, height 5 to 31, view angle 71 to 79 |
| Round him, along the name lockers | 41-42 | 3.2 s, 13 studs/s, height 11 to 16, view angle 68 to 72 |
| Past the shoulders to the dial | 43-45 | 3.6 s, 23 studs/s, height 9 to 26, view angle 71 to 79 |
| Big half circle while the lockers slam | 73-75 | 3.3 s, 31 studs/s, height 5 to 23, view angle 72 to 76 |
| Slow, he bends down to them | 76-77 | 2.6 s, 4 studs/s, height 2 to 3, view angle 68 to 72 |
| Slow push in, he tears off the 5 | 79 | 1.8 s, 2 studs/s, height 5 to 6, view angle 62 to 67 |
| Straight at the lockers, seven doors | 86 | 0.9 s, 6 studs/s, height 11 to 11, view angle 67 to 67 |
| Fast round from number to Lag | 120-123 | 3.5 s, 30 studs/s, height 5 to 17, view angle 61 to 71 |
| Pull back from the scream | 130 | 1.1 s, 9 studs/s, height 4 to 7, view angle 72 to 74 |
| Round him while he shakes | 131-135 | 4.6 s, 20 studs/s, height 3 to 9, view angle 69 to 73 |
| Almost still, tension | 136-138 | 3.5 s, 3 studs/s, height 2 to 3, view angle 66 to 72 |
| Down round him, pulled into the chest | 141-143 | 4.1 s, 14 studs/s, height 7 to 26, view angle 68 to 70 |
| One long flight at the end | 147-151 | 4.5 s, 13 studs/s, height 4 to 21, view angle 60 to 68 |

To change a take: edit it in the patch scripts (section 7), not in `src`.

## 5. The light in the hall

- Night (`ST.night()` in `Stage.luau`): no sun, `Ambient` 36, 42, 66, `ExposureCompensation` 0, `EnvironmentDiffuseScale` .1, contrast .14, bloom 0.
- **One round lamp only.** Its disc hangs at x 0, y 27.6, z 8. The light itself is a SpotLight at 0, 30, -4: angle 112, range 58, colour 214, 228, 255, with shadows. Strength 2.5 in `ST.main`, 1.5 in the takes. From second 42.02 until clip 38 the lamp hangs 21 studs nearer the camera, right over him (`ST.lampAt(-21)`).
- The other ceiling lamps are off except in the two entrance clips 30 and 31. There they glow soft warm white, 255, 236, 204.
- **One moon only.** Every window shows trees (`lm_window_nomoon.png`). One window on the long +X wall, the one nearest the front doors, has the moon (`lm_window_onemoon.png`, made by `moon1.py`, set in `Film.luau` as `ST.moonPane`).
- The old clock is dark, 92, 84, 68, because it looked like a second moon.
- The floor is dry in every clip (`ST.dry(true)`). The wet floor mirrored the lamp as a second round light.
- His face: `K.faceLight`, warm 255, 232, 214, 1.05 x 1.5, range 34, angle 44. It is 1.5 times stronger than before, because the camera went farther back. The takes add a key light from the camera side, 1.15, range 60, angle 62.
- Lag and Lily: `K.heroL`, warm 255, 232, 210, usually .75 to 1.25. Crowd: `K.kidsLight(1.5)`.
- Clip 34: at 41.51 s everything goes black (`K.dark`), at 42.02 s the one lamp comes on and he stands there.
- Morning: `ST.morning()`, ClockTime 7.9, sun 2.1, warm.

## 6. The owner's notes: what was wrong, why, and what fixed it

| Note | Why it happened | What fixed it |
|---|---|---|
| Head cut off, only a hand or body to see | Cameras of version 2 were too near | `solve.py`, section 2. Wider on the same angle |
| He floats and jumps between pictures | `LM.mix(a, b, k)` gave back the shared pose table itself at k = 0 or 1. A jump then wrote its height into "stand" for the rest of the film | It returns `table.clone(...)` now (`v3f.py`). Always change a copy of a pose |
| Feet not on the floor | Same mistake. People also sank or hung a little | `feet.py`, `feet_list.py` find it. `K.standOn` lifts anybody who is under the floor. Legs throw shadows now |
| He vanishes at once | He was hidden from one picture to the next | `slide.py`, he leaps out in 9 pictures |
| Hands and arms through bodies | Arms turned inward too far; people stood too close | `inward()` in `ST.pose` stops an arm at the own body. 4.6 studs between Lag and Lily. `bodies.py` tests all bodies |
| His claws through Lag and Lily in 76, 77 | They stood where the hand comes down | They stand at z -23.3 and -23.6, in front of the claw tips. The camera starts farther back |
| Clip 151, arms cross | Three people waved side by side | Lily and Max step 1.3 studs aside and wave with the outer hand only |
| Hug in 145, 146 | Legs and heads went into each other | One movement, `hugAll()`: he falls on his back, she lies on top, head beside his, then sits up |
| Finger size when counting | A big hand was made for the phone, it looked wrong | Everybody uses Lily's small block hand, `K.fingers(1, F, .98, ...)`. One finger goes down on each word: 22.64, 23.18, 23.62, 24.06 s |
| Words come late | The word times were not exact | Real starts were measured in the voice. `voice_v4.py` moves 11 words, for example "Boo" to 128.86 s and the last slam to 160.25 s. `NEWCUT` in `v3f.py` moves the clip starts |
| Scream too slow | The scream ran too long and the jump came late | Scream 1.25 times faster at the same pitch (`voice_v4.py`). He jumps on its first picture, clip 130. In clip 21 the scream comes right after "One" (picture 734) |
| Slams not seen | One bang was heard, but the door was already shut or not in the picture | Every bang has a door that is seen shutting. Clip 73: .13, .50, 1.10 s. Clip 86: seven doors at .13, .22, .31, .40, .49, .58, .67 s. Clip 74: his chest door at .13, then the wall one after the other |
| Chains through the floor | The chain hung lower than the floor in some poses | New chain code in `LockerMan` and `Places`; `chain_check.py` tests every picture |
| Two moons, two lamps | Round lights in windows, wet floor, clock | Section 5 |
| Clip 9, shadow at the window | It did not look like him | The outline of the real model, 12 pictures of his walk (`shadow3.py`), nearly black on grey-blue glass |
| Clip 24, two cups | One in the hand and one on the floor | One cup: it leaves her hand, falls and lies beside the coffee |
| Clip 65 | Only lockers, no need for it | Cut out (old pictures 2303 to 2357) |
| After the scream | A short empty moment | 6 pictures cut out (old 4341 to 4346) |
| Song too quiet | 18 dB under the voice | 15 dB under the voice |

## 7. Order of work and commands

Run everything from `tools`. The paths in the scripts point to `C:/Users/Admin/Downloads/roblox_studio_locker_man/`; change them on another computer. "Blender python" is the Python inside Blender 5.3.

1. Creature: Blender python `lm_tex.py <new texture number>`, then `lm_mesh.py <new mesh number> <texture number>`. Always use a new number, Studio remembers old names.
2. Look at poses: `python lm_still.py lm_crawl_front,lm_stand`, up to 5 at a time.
3. Change clips, takes and light only in `v3b.py` to `v3f.py`, then `python v3patch.py`. It rebuilds `src` from `src/before_review_v3` and builds `Takes.luau` with `fix49.py`. Never edit `src` by hand.
4. Framing: `python dump.py`, `python solve.py`, `python slide.py` (once only after each solve), `python center.py`.
5. Test before recording: `python render.py check`, `python bodies.py a b step`, `python chain_check.py`, `python feet.py a b out.json`, `python feet_list.py`. Look: `./shots.ps1 "0.1,0.5" "8,79" tag 12`.
6. Record: `python studio_view.py record`, `python fast.py 0 5093 0.3 <tag>`, `python ffpick2.py <tag> frames_rv3`, `python miss.py`, `python fast_fill.py frames_rv3 <tag>`. End with `python studio_view.py normal`.
7. Only some clips again: `python again3.py <tag> "915-1014,1596"`, `python ffpick3.py <tag> <folder>`, `python swap_in.py <folder> "915-1014,1596"`.
8. Check pictures: `python new_check.py <folder>`, `python jumps3.py frames_rv3`, `python flash.py`, `python hid.py`.
9. Sound: `python voice_v4.py`, `python lm_caps.py`, `blender -b --factory-startup -P lm_sfx_v3.py`, `python lm_cut.py`, `python lm_song_mix.py -11.99`. The voice is mono and the mix is stereo, so -11.99 there means 15 dB under the voice.
10. Review video: `python lm_review3.py frames_rv3`.
11. 4K, once, at the very end: `python lm_final5.py` (picture and captions), then `python lm_mux4k.py` (sound for both files). Phone copy: `python lm_phone5.py`.

## 8. Real times on this laptop

| Step | Time |
|---|---|
| `render.py check` | about 1 minute |
| `solve.py` | 86 seconds |
| Sound mix in Blender | about 3 minutes |
| Review video | 25 minutes (v1), about 40 minutes (v2) |
| 4K film | about an hour. The last one was finished 51 minutes after the place was saved, with the phone copy made beside it |
| Sound into both 4K files | about 4 minutes |

There is no clean record of the full recording time, so none is given.

## 9. What went wrong, so do not repeat it

- Do not make 4K before the review is approved. Quick small version first, one round of changes, 4K once.
- Do not run the phone copy beside the 4K encode: both together take twice as long. Close Studio first, memory is short.
- Studio stops a recording after 30 seconds. `fast.py` records parts of 25 seconds or less. Fill the gaps with `fast_fill.py`.
- Studio draws nothing while its window is minimised. `awake()` in `filmio.py` brings it back.
- A piece of only one picture always comes out blank and stops the recorder.
- After a daylight part the night looks grey until the light settles. Wait 7 to 8 seconds, and give new pieces a run-up of about 16 pictures.
- Never mix old and new pictures of one take: the light differs. Record the whole take again.
- Do not run `slide.py` twice in a row.
- A Studio update makes a new version folder. The meshes and pictures in `content/bubbleboy` must be copied there again.
- No elastic, rubbery, screech, moan or slither sounds for a creature. Cracking bones, breath and claws worked.
- `lm_cut.py` only fits this film: it has the cut pictures and the length 5,032 written in it. The same is true for `WANT` in `new_check.py`.

## 10. For Short 9

1. Copy `cam3.py`, `solve.py`, `slide.py`, `dump.py`, `takes_list.py`, and `view0()` and `view()` from `Flights.luau`.
2. In `dump.py` change the part names of the head and jaw (`skull`, `skulledge`, `teethU`, `skullin`, `jaw`, `jawedge`, `teethL`, `jawin`) to those of the new creature.
3. In `takes_list.py` write the new takes, and which clips must show the head. In `solve.py` set `ROOM` to the walls of the new place.
4. Start with the camera about 36 studs from a 25-stud creature, 1 to 6 studs high, view angle 72, tilted a little up. For another size, multiply the distance by its height / 25.
5. Run `dump.py`, `solve.py`, `slide.py`. `solve.py` prints every clip that is still outside the box as `OUT`.

## 11. Left out, and how to get it again

| Left out | How to get it again |
|---|---|
| Videos, recordings, frames, pictures of the film | On the owner's PC in `roblox_studio_locker_man`, or record again |
| Voice files | On the owner's PC in `source` |
| The words of the script | Taken out of the clip plan, word times and captions. `lm_caps.py` needs the full `locker_man_full_clips.json` and `word_times.json` from the PC |
| Song and creature sounds | On the owner's PC in `source` and `source/creepy` |
| Sound effects | Downloads from Mixkit. The numbers are in `source/sfx/mixkit_ids.json` |
| Roblox catalogue hair | `assets_raw` on the PC, or load it again from the catalogue |
| Places (`.rbxlx`) | On the owner's PC: `locker_man.rbxlx` |
| Creature meshes and textures | Built again by `lm_tex.py`, `lm_mesh.py`, `lm_beam.py`, `lm_sky.py`, `moon1.py` |
| Caption program `captions_kit`, ffmpeg | `npm install` in the caption kit |

Old versions left out: `version1`, `version2_with_head_door`, `version_review1`, `src_before_v3e`, `src/before_*` (except `before_review_v3`), `src/takes_v2_recorded*`, `src/camera_sample_v1`, `src/chain_new`, `src/bubble_boy`, `Aim_recorded_rv3` and `Aim_rv3_final` (older than `Aim.luau`), `lm_sfx_v3_old.py`, the one-time edits `fix1.py` to `fix48.py`, and all tools of Bubble Boy and Always Wrong that this film does not use.
