# Roblox Studio workflow (Bubble Boy, Short #7, and every clip after it)

From 22 Dec 2026 the clips are made in **Roblox Studio only**. Blender is used only as a video tool
(reading recordings, joining pictures, mixing sound), not for animation.

Output: 1080 x 1920, 30 fps. Bubble Boy is 122 clips, 4073 pictures, 135.77 s.

## What is in this kit

| Folder | What it holds |
|---|---|
| `src/` | The film. `world.luau`, `world2.luau` = sets. `cast.luau` = characters. `film.luau`, `film2.luau` = one function per clip (`S[n]`). `senslight.luau` = light and shadows |
| `tools/` | Python tools that drive Studio, take pictures, record, check, mix sound |
| `source/` | Clip list, cut times, camera notes |
| `captions_kit/` | Remotion captions in the Gneef style (`npm install` first) |
| `lighting_lab/` | Older light versions and notes |
| `assets/bubbleboy/` | Our own pictures and meshes, used as `rbxasset://bubbleboy/...` |

Not in the kit: recordings, frames, finished videos, voice and sound effect files. The sound effects are
licensed downloads, so fetch them again instead of sharing them.

## Setting up a PC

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
10. **Join.** `encode_full.py`, then captions with `captions_kit/render.mjs`, then the phone copy.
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
- Do not run old `patchNN.py` files again. They are history, and some rebuild files from old backups.

## Corrections, music and 4K (23 Dec)
- Record single clips again: `python redo.py 60-70,12-14 <tag>` with SENS=1 (old pictures are kept in `frames_before_<tag>`), then `python finish.py`.
- Flicker = two parts in exactly the same surface. Let them differ by a few hundredths of a stud; test in motion before the full recording.
- Music: `music_mix.py` (15 dB under the voice), then `audio_track.py`, then `python swap_audio.py film.mp4 ..\source\audio_track.mp4 out.mp4`; check with `chk_music.py`.
- 4K: `encode_4k.py` scales the captioned 1080p film up to 2160 x 3840, about 60 Mbps, about 40 minutes.
