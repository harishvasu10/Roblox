# Locker Man: how this place works (24 Dec 2026)

Characters are approved. The full film (153 clips) was recorded on 24 Dec 2026: `locker_man_review_v1.mp4`, waiting for the owner's review.

- `src\LockerMan.luau`: `LM.build(parent, live)`, `LM.pose(root, p)`, `LM.POSES` (crawl, stand, clap_open, clap_shut, lean, laugh). `LM.SCALE` is his size. `dial` 0-5, `door`, `leaf`, `jaw`, `eye` are per pose. Chest arms pull in and hide when `leaf` is under 30.
- `src\Stage.luau`: hall, light, boy, camera, and shots `ST.S.<name>`.
- Surfaces are made in Play with `SurfaceAppearance` + `Content.fromObject(AssetService:CreateEditableImageAsync(...))`. In Edit mode he shows plain surfaces only.
- Meshes and pictures are in the Studio version folder under `content\bubbleboy\` (lm6_*.mesh, lm5_*.png). **A Studio update makes a new folder: rebuild them there.**

Commands, from `tools\` (blender python = Blender 5.3's own python):
1. `python studio_view.py record`
2. blender python `lm_tex.py <new texture number>`, then `lm_mesh.py <new mesh number> <texture number>` (Studio remembers old names, so always use a new number)
3. `python lm_still.py lm_crawl_front,lm_stand` (up to 5 at a time)
4. `python lm_sheet.py`, `python lm_place.py`, `python studio_view.py normal` (saves the place)

Hall for the story (owner's words, 24 Dec 2026: no gym, no basketball, no TV show look): `ST.locker("SAM", k)` k = 1 open, 0 shut; `ST.allLockers(0, "LAG")` shuts all but LAG; `ST.clapper` is the bell's hammer {part, rest CFrame}; the loudspeaker is above the bell. Look at them with shots x_lag_only and x_bell.

The rusted door beside his face is off (`LM.HEADDOOR = false`, owner's words, 24 Dec 2026). Meshes are now lm8. The state with that door is complete in `version2_with_head_door\` (meshes lm7). `P.sideways` / shot lm_sideways = mouth opens sideways. Black blinkers beside the eyes hide them from the side.

Do not run `fix1.py` to `fix43.py` again: each was a one-time edit.

Version 2 (24 Dec 2026) is what is in `src\`, `tools\` and the place: meshes lm7, surfaces lm8, lamp light lm_beam3 (`lm_beam.py`), pictures in `pictures_v2\`. `lm_compare.py` puts version 1, version 2 and the reference side by side.
Version 1 is complete in `version1\` (src, tools, place, pictures; meshes lm6, surfaces lm5). To go back, copy its `src`, `tools` and place over the current ones.
Only 5 of the 9 shots have version 2 pictures; do not run `lm_sheet.py` before taking the others again.

## The film (review v1, 24 Dec 2026)

Clips: `src\Clips1.luau` (1-52), `Clips2.luau` (53-105), `Clips3.luau` (106-153); places `Places.luau`, people `People.luau`, player `Film.luau`. Finished pictures are in `frames_v1\` (5,093, all needed for the next build).

To redo clips (from `tools\`), for example 22 and 79:
1. Change the clip, then look at it: `python grab.py 0.05,0.9 22,79 t1`, `python ffpick2.py t1 stills_t`, `python sheet.py ../stills_t 1 153 ../sheet_t.jpg`
2. `python render.py check` (all frames, about 1 minute)
3. Move the old pictures of those clips out of `frames_v1` (edit the list in `putaside.py`), so old and new light never mix
4. `python make_reel.py 22,79`, set `$env:REEL='1'`, `python -u fast.py 0 5093 0.3 v1d`, clear REEL, `python ffpick2.py v1d frames_v1`
5. `python gap_reel.py` plans longer pieces round missing pictures; record them the same way. A piece of only 1 picture always comes out blank and stops the recorder.
6. `python odd.py` (Blender python) finds jumping pictures, then `python lm_review.py frames_v1 v1` (25 minutes), `python final_look.py`, `python final_sound.py`

White lamp spot on the hall floor: add the clip number to `ST.dry(...)` in Film.luau. Crowd too bright: `K.kidsLight` in Clips1.luau.
Sound: `lm_sfx.py`; captions: `lm_caps.py`; private page source: `review_page_v1\` (`page_final.py` writes the text).

## Camera sample v1 (24 December 2026): clips 1 to 5 and 29 to 46

- `src\Flights.luau` holds the 11 long takes (TK) and their action. It replaces clips 1-5 and 29-46 when it is loaded. Take the word "Flights" out of MODS in `tools\filmio.py` and the film is review v1 again. Full v1 copy: `version_review1\`.
- A take = first clip, last clip, keys {second, camera place, look at, view angle, roll}. `see` = points kids may not hide, `near` = no kid closer to the lens than this.
- Always change a COPY of a pose. `LM.mix` can hand back the shared pose itself and he then sinks into the floor.
- Tests: `grab.py`, `take_sheet.py`, `render.py check a b`, `take_report.py` (height, angle, lens, travel), `jumps.py folder` (flashes and light jumps).
- Record: `make_reel.py 41,42`, `$env:REEL='1'`, `fast.py 0 5093 0.3 tag`, `ffpick2.py tag frames_cs1`. Then `lm_sample.py frames_cs1`.
- Sound: `lm_sfx_cs.py` uses `source\creepy` for him. No screech, moan, slither or old growl.
- Page: `page_sample.py` writes `review_page_cs1\index.html`.

## Review version 2 (24 Dec 2026)
- Video: `locker_man_review_v2.mp4` (full HD), phone copy `locker_man_review_v2_phone.mp4`, page folder `review_page_v2`. Pictures: `frames_rv2` (5,093). Pictures replaced late are in `frames_rv2_old`. Source files as recorded: `src\takes_v2_recorded_final`.
- Cameras: clips 6-28 and 47-153 are takes in `tools\v2parts\film_takes.luau`; run `python fix49.py` after a change (it builds `src\Takes.luau`). Clips 1-5 and 29-46 are in `Flights.luau`.
- Recording: `python studio_view.py record`, then `python fast.py 0 5093 0.3 <tag>`, `python ffpick2.py <tag> frames_rv2`, `python miss.py`. Studio stops a recording at 30 s, so some pictures go missing: `python fast_fill.py frames_rv2 <tag>` records only those (or set LIST for chosen pictures, with a run-up of about 16 pictures so the light matches). End with `python studio_view.py normal`.
- After a daylight part, the night can turn greyish until the light settles: wait longer (fast_fill waits 7-8 s). Test with `python jumps2.py <full path of frames_rv2>`, look with `look4.py`.
- To redo clips: move their old pictures out of `frames_rv2`, fast_fill, ffpick2, jumps2, then `python lm_review2.py frames_rv2 v2` (about 40 minutes) and `python page_v2.py`. Weak clips: `tools\review2_weak.txt`.
- Known fault to fix next: clip 120 (pictures 4047-4052) the dial plate is empty before the 4 shows.

## Review version 3 and the 4K final (24 and 25 December 2026)
- Owner's rules, in every new clip: his whole head visible whenever any part of him is in the picture, the middle of the head 25 % from the top (y 480 of 1920) and never above y 288 (phone notch), x 150 to 888. Go WIDER on the same angle first, then tilt. Version 2 camera angles are approved.
- One round lamp only, above him. Windows: trees everywhere, the moon in one window only (`lm_window_onemoon.png`, made by `moon1.py`).
- A door must be SEEN shutting on "Slam", one bang per door. Arms never through a body, also not the own body. Counting hand = Lily's small hand (clip 27) for everybody.
- All code changes of version 3: `python v3patch.py` (runs v3b.py, v3c.py, v3d.py on a copy of `src\before_review_v3`). Never edit `src` by hand. Then `python dump.py`, `python solve.py` (puts his head on the line, writes `src\Aim.luau`, takes him out of the room in kids' clips where only a leg or claw would show).
- Tests: `bodies.py a b step`, `chain_check.py`, `feet.py f,f`, `render.py check`, `shots.ps1 "0.1,0.5" "8,79" tag 12`, `row.py tag f,f`.
- Sound: `blender -b --factory-startup -P lm_sfx_v3.py` (3 minutes). Voice: `source\locker_voice_v3.wav`.
- Recording as in version 2, tag `rv3`, folder `frames_rv3`. Review: `python lm_review3.py frames_rv3`. 4K final: `python lm_final4k.py frames_rv3` (captions drawn in 4K, no numbers, no music, plus voice-only and effects-only files).
### What was added in the last night (25 December 2026)
- After every `solve.py` run `python slide.py` once (never twice in a row): where he is taken out in the middle of a camera take he leaps up out of the picture in 9 pictures, so nothing vanishes at once.
- To redo clips: change `v3d.py`, `python v3patch.py`, look with `shots.ps1`, `python again3.py <tag> "915-1014,1596"` (records them with a run-up), `python ffpick3.py <tag> <folder>`, `python swap_in.py <folder> "915-1014,1596"` (old pictures go to a dated `old_pictures_...` folder).
- Checks: `python jumps3.py frames_rv3` (jumps in a take), `python flash.py` (single pictures with other light), `python hid.py`, `python seq.py`, `python row.py <folder> f,f,f`.
- 4K: `lm_final4k.py` needs about an hour on this laptop. `python lm_final4k_fast.py frames_rv3 0 5093 superfast 5` makes the pictures (`t_4k.mp4`, about 3 pictures a second), then `python lm_mux4k.py` puts the sound in for both files.
- Song: `source\locker_man_song.flac` (his own song). `python lm_song_mix.py -13.99` = 17 dB under the voice: the voice track is mono, so the song needs -14 dB in the stereo mix. `python lm_song_final.py phone` = phone copy with the song in parts.

## The finished film (25 December 2026, 3 AM)
- Length 5,032 pictures, 167.73 s: old clip 65 is out (old pictures 2303-2357) and 6 pictures after the scream (4341-4346). `source\final_list.json` says which old picture goes where. The recordings and all clip numbers stay on the old full timeline (5,093 pictures).
- Why he jumped and floated: `LM.mix` handed back the shared pose table itself, and a jump then wrote its height into it for the rest of the film. It returns a copy now (`v3f.py`). Check feet with `python feet.py a b out.json`, `feet_list.py`.
- `v3patch.py` now also runs `v3e.py` and `v3f.py`; new clip starts are in `v3f.py` (NEWCUT). After `solve.py` and `slide.py` always run `python center.py` (clips 141-144).
- Checks of new pictures: `python new_check.py <folder>` (three stills of every clip, jumps, light), `python strip2.py n,n`, `python end_check.py <video>`.
- Sound, in this order: `python voice_v4.py` (faster scream, real word times), `python lm_caps.py`, Blender `lm_sfx_v3.py` (full length: `v4_full_voice.wav`, `v4_full_sfx.wav`), `python lm_cut.py` (cuts voice, effects and captions), `python lm_song_mix.py -11.99` (= song 15 dB under the voice, the level of the final).
- 4K: `python lm_final5.py` (one encode, picture only, `t_4k.mp4`), `python lm_mux4k.py` (sound into both files, picture copied). To change only the song: put the new song in `source`, run `lm_song_mix.py` and `lm_mux4k.py`; no new picture is needed.
- Phone copy with the song: `python lm_phone5.py`. Do not run it beside the 4K encode: both together take twice as long. Close Studio before the encode, memory is short.
