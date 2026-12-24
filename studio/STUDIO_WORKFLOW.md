# Roblox Studio workflow (Bubble Boy, Short #7, and every clip after it)

From 22 Dec 2026 the clips are made in **Roblox Studio only**. Blender is used only as a video tool
(reading recordings, joining pictures, mixing sound), not for animation.

Output: 1080 x 1920, 30 fps. Bubble Boy is 122 clips, 4073 pictures, 135.77 s.

## Agents, in the order they are used

| Step | Agent (`.claude/agents/`) | What it gives |
|---|---|---|
| 1. Script | `script-writer`, with `channel-analyst` for studying competitors | The story, scored before it goes on |
| 2. Voice | Harish makes it in ElevenLabs | The final voice file |
| 3. Clip lengths | `clip-timer` | Clip list and cut times |
| 4. Camera | `camera-director` | One SensBlox move for each clip |
| 5. Light and camera check | `sensblox-director` | The light for each place |
| 6. Shadows | `sensblox-shadows` | Ground, room and face shadows |
| 7. Captions | `caption-maker` | Gneef-style words, one at a time |
| 8. Background music | `music-director` | A cue plan and music under the voice, see `../music/` |

**Newest film: [LOCKER_MAN_GUIDE.md](LOCKER_MAN_GUIDE.md) (Short #8).** Camera style, where the creature's head goes (the 25% line), every correction with its cause, and the order of work. Where it differs from this page, the guide wins.

Get Harish's yes on the short sample before the full recording.

## What is in this folder

| Folder | What it holds |
|---|---|
| `src/` | The film. `world.luau`, `world2.luau` = sets. `cast.luau` = characters. `film.luau`, `film2.luau` = one function per clip (`S[n]`). `senslight.luau` = light and shadows |
| `tools/` | Python tools that drive Studio, take pictures, record, check, mix sound |
| `source/` | Clip list, cut times, camera notes |
| `assets/bubbleboy/` | Our own pictures and meshes, used as `rbxasset://bubbleboy/...` |
| `locker_man/` | Short #8: all final scripts, the camera of every picture, light, checks, and `HOWTO_LOCKER_MAN.md` |
| `history/` | Old patches, old versions and early tests. For reading only, do not run them |
| `../captions/` | Caption tool. The scripts expect it on the PC as `captions_kit/` next to `tools/` |
| `../lighting_lab/`, `../camera_lab/`, `../scripts_lab/` | The books with the measured numbers |

**Not here, on purpose:**
- Recordings, frames, finished videos and the voice file (too big).
- Sound effect files (licensed downloads). `tools/getsfx.py` finds them again.
- The hair files `hair_*.mesh` and `hair_*.png`. They come from Roblox's catalog and this repo is public. `tools/make_assets.py` downloads and colours them again.

## Setting up a PC

Copy this `studio/` folder to the PC first. For the hair, make an empty `assets_raw` folder next to `tools/`, put your Studio version folder's name in the `OUT` line of `make_assets.py`, and run it once. Do this **before** step 2, because it also writes older copies of some pictures that step 2 replaces.

1. Install Roblox Studio, Python 3 with Pillow, Node.js and Blender 5.x.
2. Copy `assets/bubbleboy` to `%LOCALAPPDATA%\Roblox\Versions\<current Studio version>\content\bubbleboy`.
   A Studio update makes a new version folder, so copy it again after an update.
3. In Studio, turn on the Studio MCP server in the Assistant settings. `tools/studio.py` talks to it.
4. The tools contain fixed folder paths (`C:\Users\Admin\Downloads\roblox_studio_sample`). Change them on another PC.
5. Run every tool from the `tools` folder.

## Making a clip, start to finish

1. **Plan.** Cut times go in `source/cuts.json` (seconds). Cut right after the last word. No silent shots.
2. **Sets and cast.** Edit `world*.luau` / `cast.luau`, then `python build.py world,world2,cast`.
3. **Clips.** Write `S[n] = function(t, u, f, a, d)` in `film2.luau`. `t` = film time, `u` = 0..1 through the clip,
   `a` = seconds since the clip started. The camera is
   `fly(u, {T = target, H = picture height in studs, y = yaw, p = pitch, f = height of the target in the picture, v = field of view}, {...end}, "glide")`.
4. **Check for errors.** `python render.py check` runs every clip. It must say `0 different errors`.
5. **Look at pictures.** `$env:SENS="1"; python render.py set 9,11,12` writes `sheet.jpg`. For exact times:
   `python render.py test 14.85,37.57`. Check the start and the end of every camera move, not only the middle.
6. **Short sample.** `python reel.py 21,1,19` makes `light_sample.mp4`. Get a yes before the full recording.
7. **Record.** `python studio_view.py record`, then `$env:SENS="1"; python -u fast.py 0 4073 0.3 final`.
   The film plays in slow motion and every picture carries a small code in the margin.
8. **Pick pictures.** `python allpick.py final frames_final` finds each picture by its code. `missing []` must be empty.
9. **Sound.** `blender -b --factory-startup --python-exit-code 1 -P sfx.py`
10. **Join.** `encode_full.py`, then captions with `captions_kit/render.mjs` (see `../captions/RENDER_ON_PC.md`), then the phone copy.
11. **Finish.** `python studio_view.py normal` puts Studio back and saves the place.

## Light rules

- `SENS=1` must be set, otherwise the old light is used.
- After a jump to another place the light needs **5 to 8 seconds** to settle. Pictures taken sooner are wrong.
- Clear shadows on the ground, soft faces: the shaded side of a face stays at 80 to 85% of the lit side.
- Shadows disappear when there is too much fill light. Keep `EnvironmentDiffuseScale` low (.15 sunny, .3 to .5 inside and at night).
- At night the hero is a little brighter than everybody else.
- Studio darkens a normal night sky until it is black, so the night sky is five big pictures around the shot (`night_*.png`).
- Numbers for each place are in `SL.T` in `senslight.luau`. `light_tune.py` measures them against SensBlox.

## Look rules

- The teal marbled jacket belongs to the hero only. Black pants, white side stripes, black centre.
- Only the hero's family has white skin.
- Main character in the centre with space around them. Nothing important between 65% and 71% down the picture: captions go there.
- Hands and bodies never pass through each other.

## Things that cost time

- Studio remembers pictures by name. A changed picture needs a **new file name**.
- One heavy job at a time, at low priority. The laptop froze once when two ran together.
- `ParticleEmitter` does not work in slow motion. Use picture sprites.
- Studio stops a recording after 30 seconds, so `fast.py` records in parts of 25 seconds or less. A blank part is recorded again.
- Do not run the old `history/patches/patchNN.py` files. They are history, and some rebuild files from old backups.

## Corrections, music and 4K (23 Dec)
- Record single clips again: `python redo.py 60-70,12-14 <tag>` with SENS=1 (old pictures are kept in `frames_before_<tag>`), then `python finish.py`.
- Flicker = two parts in exactly the same surface. Let them differ by a few hundredths of a stud; test in motion before the full recording.
- Music: `music_mix.py` (15 dB under the voice), then `audio_track.py`, then `python swap_audio.py film.mp4 ..\source\audio_track.mp4 out.mp4`; check with `chk_music.py`.
- 4K: `encode_4k.py` scales the captioned 1080p film up to 2160 x 3840, about 60 Mbps, about 40 minutes.
