# Shorts workflow (approved by Harish, 2026-12-11)

This is how every Short on the channel is made. **Short #2, "The Ice Cream Truck Only Comes At Midnight"**,
final version v15, is the reference: match its look, sound, pacing and checks.
Harish: "I like this output... we are going to follow the same steps for our upcoming shots."

The final Short #2 file is **`short02_FINAL_youtube_v15.mp4`**. It is kept in the project files
(`short02/final_youtube/`) and in Harish's PC Downloads folder. It is not in git because the repo is public
and the file is over GitHub's 100 MB limit. Section 11 has everything needed to rebuild it from this repo.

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
