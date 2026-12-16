# Shorts workflow

**Current reference (2026-12-16): Shorts #5 "snow globe" and #6 "My Gift Was Empty" -> section B.**
Harish 2026-12-16: "whatever we have done [on #5 and #6] ... we should follow same for all our shots hereafter."
Section B wins wherever it differs from section A (Short #4) or the older Short #2 notes (sections 0-12).

Final videos are not in git (public repo, files over GitHub's 100 MB limit). They live in the project files
(`shortNN/final/`) and in Harish's PC Downloads; everything needed to rebuild them is in this repo.

---

## B. Shorts #5/#6 workflow (new reference, 2026-12-16)

### B1. Story, voice, title
- New story FORMAT every time, taken from competitor hits (nature event, forbidden pair, power object, elimination
  game, sense rule...). Tone is always horror/thriller. NOT the lost/monster-parent shape again.
- Pitch 5 trending topics -> he picks -> script (~450 words, hook "In this world, ..." line 1) -> his OK.
- Voice: ElevenLabs Adam, eleven_v4, ONE take only. cut_pauses 0.12 -> rubberband `-3 -p 4 -T 1.03`, then `-3 -F -p -2`.
  ASR check every word. Send the voice alone for OK. He trims endings himself ("end on ...").
- Title: titles.md method (competitor titles + search data), 3-5 words + 1 emoji.

### B2. Cast and look (stills first, his OK before animation)
- Blender bpy cast (`blender/build_short06_cast.py`); ORIGINAL skin/body colours (pale SensBlox skins OFF);
  hair tight on the head; mouths never wider than the face; blink on big characters.
- REAL-WORLD look, copied from SensBlox side by side (`refs/sensblox_stairway/`): textures, real snow, painted
  lap-siding houses, PBR interiors, real fire shader, starry sky. Compare FIRST, then change. Nothing plain.
- No flicker: every decal/frame >= 2 cm off its backing; no coplanar box ends; shadow normalBias 0.02.

### B3. Animation (three.js page `web/short06.html`)
- SensBlox motion (`sensblox_motion` rules): ~3.6 s clips, camera moves from frame 0 at CONSTANT speed
  (arc-length CatmullRom `camPath`), no ease-to-stop, no wobble; poses held, changes only on key words (0.25 s).
- Every clip acts out the exact script line under it. Characters centred, eye line ~1/3, no giant faces.
- Fast whip transitions on cuts (WHIPP pass, half strength), but a clean cut where he asks (shot.noWhipIn).
- HOOK in the first 3 s: one clear action from frame 1 + a payoff by ~2 s (v12: kid shakes, tears and opens the
  gift, gold power bursts out), no zoom out, no camera effects; then a clean cut to the wide.
- Grips touch the prop (`gift.hold`), feet on the ground (`groundY`/`sitOn`), no clipping (props in front of bodies).

### B4. Review rounds
- Render scale 0.4 (3 workers), `render/review/encode_review.sh FRAMES VOICE N OUT` burns frame numbers.
- He sends notes by FRAME number. Fix only those; v2+ is LOCKED ("don't change anything from this").
- Keep only the newest review files in project files (10 GB cap).

### B5. Sound
- SFX: ElevenLabs sound-effects v3 (Epidemic downloads are forbidden on his account).
  1) `tools/make_short06_audio.py VOICE OUT` = key spots, approved by him on a numbered screenshot sheet;
  2) `tools/make_short06_sfx_layer2.py BASE OUT` = "SFX for EVERYTHING": ambience bed per place, a whoosh on every
     whip cut, footsteps/doors/lights/bells/fire foley; then 2-pass loudnorm -14 LUFS / -1.5 dBTP.
- Music: ElevenLabs music v2.5, instrumental, duration = film length, prompt timed to the story beats (mm:ss).
  Send options as full-film 720x1280 ~2.5 Mbps previews (~45 MB, load fast); the master goes to his PC. `tools/add_music_short06.py M1[,M2] MIX VOICE OUT U1[,U2]`:
  he could NOT hear music 15 dB under with a hard ducker; final rule = music clearly audible (~4-8 dB under the
  voice RMS), ducking capped at 6 dB, 4 dB presence dip. #6 pick: haunted-bells ambient + "haunted museum" BGM.
- Short #5 version of the same: `tools/make_short05_audio.py` (SFX auto-ducked >= 3 dB under the voice in 0.4 s
  windows) + `tools/music/capmix.py` (static N dB under, CAP dB cap while he speaks, presence dip; #5 final 12/9,
  music-box lullaby +3 dB). Recorded SFX only: code-made whooshes/clicks/chimes sound cheap.
- Competitor audio can't be fetched here (yt-dlp 403); a real music analysis needs vidiq_video_watch (25 credits
  per video, ask him first), otherwise work from our competitor notes and say so.
- Audio-only changes never re-render video: remux with `-c:v copy` (~1 min).

### B6. Final (4K)
- Full render at scale 1 (1080x1920), 3 workers + 8 GB swap; check no PNG < 300 KB (lost WebGL = black).
  `render/final/finish_4k_short06.sh` = wait, re-render changed/bad frames, lanczos 2160x3840 + unsharp 0.45,
  x264 medium crf 15 maxrate 80M (~3.5 fps, ~20 min).
- CAPTIONS ARE NOT IN THE PAGE: Remotion `remotion/src/Root.jsx` comp `ShortNNCaptions` (y 0.545 safe band),
  `npx remotion render ... --sequence --scale=2` (~4 min), overlaid in the 4K encode. Never deliver without them.
- Short #5 finish chain: `render/short05/README` (queue render, reels, flick.py, strip/sheet).
- Deliver ONE upload-ready file named by the title (not parts): `render/final/zip_parts_for_pc.sh FINAL.mp4 /mnt/project-files/shortNN/final/4k_parts` ->
  device_commit_files to `Downloads\shortNN_4K_parts` (~13 parts per call, 4 calls in parallel) -> join via
  Remote Control (copy /b, tar -xf, check size + MD5). Upload text (title, description, pinned comment) in
  `shortNN/final/upload_text.txt`. ETA in IST for every step.

---

## A. Short #4 workflow (reference 2026-12-14, superseded by section B where they differ)


### A1. Story and reference
- Major competitor now: **SensBlox** (copy his *style*: actions, camera, framing, look; never his stories).
  Gneef/Volze stay benchmarks. Study notes: `refs/in_this_town_guide_lessons.md`, `refs/version_six_lessons.md`.
- Script shape: "In this world, [rule]" + proof shot, "nobody knows why", family heart (lost parent), narrator's
  skill set up early and paid off, a dangerous walk, a WARM cycle ending that echoes the rule. ~450 words, ~2:20.
- Text: `voice/short04_script.txt`. Voice: same ElevenLabs Adam chain as section 2, one continuous rubberband pass.

### A2. Look
- Cast: Blender scripts `blender/build_short04_cast.py`, layered 3D clothes `blender/s4_layers.py`,
  zombie gear `blender/s4_zgear.py` (12 zombies + Mom zombie, every one different: hats, vests, rips, moss).
- Faces: SensBlox-style atlases (`tools/make_faces_sens.py`, `useSensFaces()` in `web/lib/roblox.js`),
  zombie faces `tools/make_faces_zombie_ref.py` -> `assets/faces_zombie_ref.png`.
- Texture pass `web/short04/texture.js` (`matteDetail`): matte, textured cloth/skin; main cast shaded to 0.82
  (Harish: the cast was "too bright"). Zombie cloth faded and dusty.
- World: `web/short04/town.js` (street, chalk loops, houses scaled TOWN_K 1.5 so doors are ~1.4x a character),
  `web/short04/city.js` (ruined towers, vines, instanced horde `massCrowd` of ~6k with `push(pts, R)` so it steps
  aside for runners). Painted sky canvas; the HDRI only lights (its photo horizon showed trees).
- Light: white sun + blue sky (no golden haze), per-shot face key at 45 deg + rim (`faceLight`).

### A3. Film page: `web/short04.html` (three.js, rendered headless)
- Everything runs on the **voice clock** (`web/short04_words_raw.json`): `S(k)` = sentence start, `Wd(k, i)` / `wt(i)` = word start.
- Place 1 = `SHOTS` (hook, A0-A9); the rest = `SH2` built with `add(t0, place, mood, note, run, hero)`.
  Moods: day / dawn / rain / flash / warmflash / night / storm. One place per set (street, kitchen, school).
- **Camera grammar (SensBlox):** long shots most of the time (character ~2 m, camera 6-8 m away), alternate
  angles (left/right, close/long), extreme angles for world beats: rocket pull-back, ground level along the line,
  top-down, backward tracking, worm's-eye, crane glide, orbit, drone, one-take Catmull-Rom ending (`ENDK`).
  No fog in long shots. No handheld shake at all (`hh()` returns zero).
- **Same-place glides:** consecutive shots in the same place ease from the last pose into the next
  (`endPose` / `glideFor` / `applyGlide`, `glide1` for place 1). Skipped for > 35 m, > 2.4 rad, a house in the way,
  or a place/mood change (those are hard cuts). `?glide=0` turns them off.
- **Safety framer** (`planShot` samples each shot once; `fitsAll` tests the frame, `applyPull` applies the pull): pulls the camera back or
  widens the lens until every visible character fits (head <= ~9.5 % of frame height, waist-up in frame), hides crowd
  members within 2.6 m of the lens or between lens and a character, keeps the lens under roofs.
  Planned once per shot, so nothing pops mid-shot. `sh.nofit` / `sh.keepNear` opt out.
- **Ground clamp** (`groundAll`, `groundCrowd`, `floorY` raycast): after every shot pose, any character or zombie whose
  lowest visible point is below the floor is lifted onto it, so kneeling bodies, feet and shoes never sink.
  Kneel pose = legs folded behind with the torso pitched (legs are children of Torso).
- Decals (chalk drawings, arrows, red ring) sit on `surfaceY + 0.012`; paper litter is hidden under drawings.
- Crowds: flocks plus a few loners, never one carpet (`spaced()` keeps 1.25 m between all crowd spots);
  zombies wander/shuffle (`wander`), not only wave their hands. Runners take an S path and the horde parts.
- Faces switch on key words (`face()`); mouths move only for on-camera speakers (`talkFace`).

### A4. Checks before Harish sees anything
- Stills by frame number: `render/review/stills_by_frame.sh name "k1,k2"` (labelled F = k+1, like his notes).
- 1 frame/s contact sheets: `render/review/contact_sheet.sh outdir "t0 t1 step"`.
- Probes (`render/probe.mjs --script`): `render/checks/short04_cam.js` (camera pose per frame: jumps, jitter),
  `render/checks/short04_sink.js` (anything below the floor). Flicker scan = frame diffs per shot (median x3 spikes).

### A5. Review rounds (average quality, frame numbers burned in)
- Full render at scale 0.4: `render/review/render_review.sh web/short04.html 139.62 /tmp/r4` (~45 min, 4 workers).
  Keep the turn alive while it runs (background renders die when the turn ends).
- Encode with the burned frame counter: `render/review/encode_review.sh /tmp/r4/out/frames /tmp/aud4/mix.wav 4189 out.mp4`.
- Harish replies with frame numbers ("F2570"): still k = N-1, t = (N-1)/30. Fix, re-check those stills, re-render.
- Keep only the newest review video in project files (storage is 10 GB); delete older ones once a new one is out.
- 4K, captions and music only for the final.

### A6. Sound: all made in code (`tools/make_short04_audio.py`)
- `python3 tools/make_short04_audio.py <voice.wav> <out_dir>` -> `sfx.wav`, `bed.wav`, `mix.wav` (-14 LUFS).
- Beds per place/mood: day air + distant horde, rain shower, night crickets, kitchen room tone, storm rain
  (muffled under the school roof), dawn birds.
- Spot effects for everything on screen: chalk strokes, footsteps (dry/wet), zombie moans and shuffles, palms on the
  invisible wall, brush scrub, radio static, thunder, siren, the leap and landing, the horde stopping dead,
  the chalk slide, door, soft bells on the warm ending. Cue times from the shot table and word times (`W(word, after)`).
- Levels: SFX bus -27.5 LUFS, bed -36, voice loudnorm -16, static gain to -14 (never dynamic loudnorm on the
  final mix), resample after loudnorm. Subtle, never over the voice, no screechy stings, no squeaks.

### A7. Photoreal look (approved 2026-12-14 20:01 IST, "these are good, go forward")
- Harish's bar after round 1 ("it's nothing about the realism"): **photoreal world like SensBlox**. Ask for 2-3 stills before each step.
- In `web/short04.html` (REAL block, `?look=old` = previous look): low warm sun, less fill, filmic S-curve + split tone,
  4k Poly Haven puresky skies per mood, 2k texture sets (`globalThis.TEXRES`, pbr falls back to 1k), `triplanar()`
  world-space grime on plain surfaces, weathered store walls + shutters/pipes/AC/streaks, wet roads + puddles in rain,
  contact-shadow blobs, light hero DOF, motion blur capped ~1 px, grain.
- Fog rule (Harish): never a blanket haze. Only small local fog patches (`FOGP` sprites, fade near the lens) + far skyline fog.
- Cast heads lean to the audience (`AUD` 0.7); characters must not keep looking at the ground. "Don't change what is already good."
- Page load is ~2-3 min in swiftshader with this look.

### A8. Final render and delivery (Short #4, 2026-12-14/15)
- Title first, by the title method (`competitors` + Google Trends/vidIQ): Short #4 = **"Zombies Can't Cross Chalk 🧟"**.
  Upload text (description, hashtags, pinned comment question) goes in the project's `final/upload_text.txt`.
- Render 1080x1920 frames at scale 1 with **3 workers** (4 OOM): `render/final/render_final.sh web/short04.html 4189 /tmp/fin`
  (adds swap, restarts a worker after "Context Lost", deletes the tiny black PNGs it wrote). ~30-40 frames/min, ~2 h.
  Stay in the turn: renders die when the turn ends AND at context compaction; relaunch with `SKIP_EXISTING=1`.
- QA: `python3 render/final/flicker_scan.py /tmp/fin/out/frames 4189` (missing, black, one-frame spikes, tiny PNGs).
  Look at any spike: one was a wrong-shot frame written during a lost context.
- 4K: `render/final/encode_4k.sh /tmp/fin/out/frames mix.wav "Title 4K.mp4"` (lanczos 2160x3840, crf17, 35M, ~620 MB).
  Harish chose this "4K from 1080p frames, on time" over a native 4K render. No 1080p copy needed.
- To his PC: `render/final/split_for_pc.sh "Title 4K.mp4" /mnt/project-files/<short>/final/4k_parts zc4k`, then
  `device_commit_files` ~9 parts per call into `Downloads\<folder>`, check sizes with `device_list_dir`, then a
  Remote Control session joins + unzips and opens the video for him (he taps Allow). He uploads to YouTube himself.

### A9. Mistakes from the Short #4 final (do NOT repeat)
- **Road decal flicker:** transparent decals (oil stains y 0.064, gutter debris 0.066) almost on the road surface
  z-fight with the road and with chalk drawings -> Harish saw the road under the chalk, side zombies and the lunch bag
  flicker. Next time: keep decals >= 2 cm above the surface they sit on (or bake them into the road texture), and
  check a slow close-up shot frame by frame (pixel heatmap) before the full render.
- **Over-sharpening shimmer:** FILM sharpen 0.55 + 4K unsharp 0.6 on fine 2k textures sparkles as the camera moves.
  Keep page sharpen <= 0.3 when the 4K unsharp is on.
- `render/final/despike.py` (post filter) hides decal flicker but blended caption words, so Harish kept the
  unfiltered file. Only use it with the caption band masked, and show him a sample first.
- Workers are deterministic (a single-worker re-render matched the 3-worker frames), so interleaved lists are fine.
- Leave a 30-minute margin before his upload time for a last fix.

---

## 0. Standing rules (apply to every step)
- **Niche:** original horror Roblox-style stories (monsters, hauntings). Benchmarks are Gneef and Volze.
  Never reuse their premises.
- **Format:** 1080x1920, 30 fps. Aim for 2:30 to 3:00, but retention beats length, so never pad.
- **Voice from frame 0.** Cut to black right after the last word. No shot is silent.
- **No glow haze.** Keep lights bright but crisp. Bloom 0.16, radius 0.08, threshold 0.95. No visible light cones.
- **No geometry glitches:**
  - No z-fighting and no flicker. Decals and panes sit at least 2 cm off surfaces.
  - Vehicle shells never share faces with their inner parts.
- **No clipping** through bodies, props, fences or walls. Characters jump fences with an arc, a crouch and a landing,
  and climb down out of vehicles.
- **No pitch-black frames.** Night rooms stay readable. Vehicle glass shows a dark street, never black.
- **No giant faces.** Frame at least head and torso, ideally waist-up or full body, and keep it centred.
- **Text boards** (notes, menus):
  - Start wide with every line visible, then a subtle push-in only.
  - No glow on text.
  - Animate the board (marker strikes one by one) rather than just zooming in.
- **Cameras:**
  - Cut between angles instead of long zooms. Slow push-ins and low angles by default.
  - Snap zoom for shocks, tilt-up for reveals, an orbit for the final twist.
  - Use slow, held gestures near the lens, because fast swings read as camera shake.

## 1. Script (Harish approves)
- **Competitor format:**
  - Line 1 is the hook, "In this town/world, [rule]...", and shot 1 shows proof of the rule.
  - A first-person kid narrator.
  - A twist that turns the rule against itself.
  - An ending that is a loophole, an ironic punchline or a **cycle** (Short #2: Sam becomes the new driver).
- About 160 wpm. Script text lives in `voice/<short>_script.txt`.

## 2. Voiceover: approved template "voice V7 / voice A fixed" (Harish approves)
Full template: [`voice/README.md`](voice/README.md).
1. **Generate the take.**
   - ElevenLabs, paid **Creator** plan (required: the channel is monetized).
   - Voice **Adam - Dominant, Firm** `pNInz6obpgDQGcFmaJgB`, model **eleven_v4**.
   - Use the **plain script with no audio tags**. A `[dramatic, exaggerated]` tag made the hook shout an octave high.
   - Never use anything made on a free plan in an upload.
2. **Cut pauses** to about 0.12 s.
3. **Make the kid voice in ONE continuous Rubber Band R3 pass over the whole take.**
   - Never process phrase by phrase: that caused the "shattering" and warble.

   ```
   rubberband -3 -p 4 -T 1.03 raw.wav kid.wav      # +4 st (x1.26), formants shift -> kid
   rubberband -3 -F -p -2 kid.wav kid_final.wav     # -2 st keeping kid formants -> body f0 ~154 Hz
   ```
4. **Re-voicing onto an existing picture:** use `voice/place_phrases.py <words.js> <old.wav> <take.wav> <out.wav> 4 -2`.
   - It places phrases at the caption times and squeezes only the overlong ones.
   - Chunk tails are cut at the midpoint of the gap, so no sound plays twice (this fixed the "stutters").
   - Harish rejected natural-timing re-times. The voice must fit the picture.
5. **QA before sending:**
   - `voice/qa/asr.py` and then `voice/qa/compare_words.py`: every caption word must be heard. Short #2 heard 455/458;
     the rest are only 11:59 and streetlight splits. Median offset 0.04 s.
   - `voice/qa/voice_match.py` against the approved voice: body f0 about 154 Hz, and the hook not higher than about 190 Hz.
6. **Send the voice alone** (mp3) for approval **before** building or re-rendering video.

Approved Short #2 voice file: `short02/voiceover_adam_robloxkid_v9A_paid_fixed.wav` (project files).

## 3. Captions timing
Run faster-whisper word times, then `tools/make_words.py` to make `web/<short>_words.js`. Each word is styled:
- white for normal words
- **yellow** for keywords
- **red** for scary words

The same words feed Remotion as `remotion/src/<short>_words.json`.

## 4. Cast, sets, props (Blender bpy, then GLB)
- `blender/build_characters.py`, `build_props.py`, `build_<short>.py` (sets and vehicles), and `build_monster.py`.
- Use the v2 cast: sculpted hair, accessories and printed outfits (`tools/make_prints.py`, `tools/make_faces.py`).
- Dress sets with plenty of props.

## 5. Animation page (three.js)
- `web/<short>.html` plus `web/<short>/sets.js` and vehicle files. Use the toolkit in `web/lib/` (`roblox.js`, `look.js`, `fx.js`).
- `world(T)` places every actor and the lights continuously. The `SHOTS` list picks the set and camera for each cut.
- Look kit: HDRI and PBR, GTAO, DOF, a light bloom and a colour grade.
- **Pacing:**
  - Average shot 1.6 to 1.8 s (Short #2: 84 shots, average 1.73 s).
  - Split anything over about 2.5 s into new angles, but keep designed reveals.
- **faceCam:** measure the clear distance once per shot at load, so the lens never hops.
- **Gotchas:**
  - Move pose and rotation switches to the cut.
  - World events at T > start need T + 1e-4.
  - Hide lamp poles when the lens rides with a vehicle.
  - Leave aisles at least 1.4 m wide.

## 6. Render
```
node render/render.mjs web/short02.html out/short02 --query nocap=1   # picture frames, 4 workers via --start/--frames slices
node render/stills.mjs web/short02.html out/stills --scale 0.4 --frames 10,80,150   # quick looks
```
- Re-render **only changed frames**: use a camera and character hash diff (`render/probe.mjs`), then `render.mjs --list file`.

## 7. Self-QA before Harish sees anything
- `tools/scan_short02.py <frames>`: a frame-diff glitch scan for pops, camera hops and flicker.
- `render/probe.mjs --script render/checks/short02_clip.js`: checks characters overlapping and clipping.
- **Coplanar / z-fight ray scan** on vehicle bodies: ray pairs less than 4 mm apart.
- A contact sheet of the start, middle and end of every shot, checked for giant faces, foreground blockers, clipping and black frames.

## 8. Review round (Harish picks redos)
- `tools/cut_short02_clips.py <frames> <mix.wav> <out>` makes one MP4 per shot, a numbered review reel and a contact sheet.
- Harish names the shots to redo. Re-render only those frames, merge them as patch directories, then scan again.

## 9. Captions layer (Remotion)
- Composition `Short02Captions` in `remotion/src/Root.jsx` (Lilita One, word-by-word pop).
- Render it as a transparent PNG sequence:

```
npx remotion render src/index.js Short02Captions out/caps --sequence --image-format=png \
  --image-sequence-pattern='f_[frame].[ext]' \
  --browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
```
- `tools/assemble_short02.py` composites base and patch frames with the captions and encodes the picture:
  - H.264 High 4.2, bt709, GOP 15, 2 B-frames, CFR 30, crf 18, maxrate 16M.

## 10. Sound: all made in code, no stock (`tools/make_short02_audio.py`)
- **SFX rules:**
  - Never go more than about 4 s without an accent.
  - Hits (sting + boom) land **on** the reveal word.
  - A soft swish 0.18 s before each change of place.
  - Foley for every visible action (coins, doors, brakes, footsteps, gum).
- **Music bed:** ducked under the voice (about -7 dB while talking).
- **Diegetic theme** (Short #2: the truck music box, `tools/make_truck_theme.py`, an original A-minor tune):
  - Placed in video time, with distance and level curves: far is quiet, near is clearer, muffled indoors.
  - Never cut off abruptly on an insert shot; ease it in and out.
  - **Level: very low.** `TRUCK_DB = -19` (about -23 dB under the voice). -12 and -14.5 were "way too loud".
  - The bed is 3 dB lower while the theme plays (`BED_TRIM_DB = -3`).
- **Voice:** `VOICE_DB = -16.2`, gain set by speaking level.
- **Run:** `python3 tools/make_short02_audio.py <voice.wav> <out_dir> 0`. It prints the voice and truck levels.

## 11. Export (`tools/export_youtube.sh`)
```
tools/export_youtube.sh <picture.mp4> <out_dir>/mix_raw.wav <export_dir> <name>
```
- **Two-pass loudnorm:** -14 LUFS, -1.5 dBTP.
- **Master:** the picture stream is copied; audio is AAC 48 kHz stereo 384k with faststart.
- **`_small` copy** (about 10 Mbps, crf 20): use it for downloads and for uploading. It looks the same on YouTube.
- **`parts/`:** 22 MB pieces plus `join_video.bat`, because copies to Harish's PC are limited to 25 MB per file.
  Copy the parts to `C:\Users\Admin\Downloads\<name>_parts\`, then join them (Remote Control, or he double-clicks the .bat).
- **Verify with stream hashes** (`ffmpeg -f streamhash`), not file MD5. Shared folders add a metadata stamp.

## 12. Before delivery
- Check against the competitor norms: hook in line 1, no dead air (gaps under 0.3 s), 1-3 word captions, a hard cut on the last word.
- Deliver the file in the chat and on his PC. Leave the thread open until Harish says it's good.

---

## Short #2 final record (v15, 2026-12-11)
| Part | Final |
|---|---|
| Picture | v7 render (84 shots, average 1.73 s) + Remotion captions = `short02_final_youtube.mp4` video stream |
| Voice | ElevenLabs Adam eleven_v4 (paid), plain take with a calm hook re-take; V7 chain; `place_phrases.py` with clean joins -> `voiceover_adam_robloxkid_v9A_paid_fixed.wav` |
| Music / SFX | `make_short02_audio.py` @ this commit: truck theme TRUCK_DB -19, NEAR_TRIM 0.25, freezer insert music 14.7-19.0 s, bed -3 dB under the theme |
| Master | -14.2 LUFS, peak -1.4 dBFS, 145.4 s (2:25), 1080x1920, 30 fps |
| Files | `short02/final_youtube/short02_FINAL_youtube_v15.mp4` (297 MB master) and `short02_FINAL_youtube_v15_175MB.mp4` (upload copy, on Harish's PC as `Downloads\short02_FINAL_youtube_v15.mp4`) |

**What Harish changed along the way (lessons):**
- **Voice:**
  - The hook shouted when tagged, so use no tags.
  - Per-phrase pitch-shifting "shattered", so use one pass.
  - Doubled sounds at the joins stuttered, so cut tails at the gap midpoint.
- **Look:**
  - Glow haze, giant faces and truck-bottom flicker (shared faces) were all fixed.
  - The camera hopped inside shots, so measure the clear distance once per shot.
- **Edit:** silent intro and outro shots were cut, and the voice starts on frame 0.
- **Music:** the truck theme was wanted, but quiet: about -23 dB under the voice.
