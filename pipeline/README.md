# Roblox-style animation pipeline

> **Making a new Short? Follow [WORKFLOW.md](WORKFLOW.md)**, the approved step-by-step process (Short #2 v15 is the reference).

**Blender** models the characters and sets. **three.js** animates them. The renderer turns the animation into a vertical **1080x1920, 30 fps MP4** that you can drop straight into CapCut.

```
blender/*.py  ──(bpy, headless)──►  assets/*.glb  ──►  web/<shot>.html (three.js)  ──►  render/render.mjs  ──►  MP4
tools/make_faces.py ──► assets/faces.png (2D face decals, swapped per shot like Roblox)
```

## How you get your animations

Claude runs this whole pipeline in its cloud workspace. It builds and renders each animation there, then posts the finished MP4 in the project chat. You don't need to install anything to receive animations.

To run the pipeline yourself, or to look at the characters in Blender, follow the steps below.

## One-command setup

You need Python 3.13 and Node 18 or newer. Then run:

```bash
cd pipeline
bash setup.sh
```

The script does five things:

1. Installs Blender as a Python module (`bpy` 5.3) in `~/.roblox-bvenv`.
2. Installs ffmpeg.
3. Installs three.js.
4. Installs headless Chromium.
5. Builds every asset.

You can re-run it safely, because it skips anything already installed.

The textures and skies are CC0 assets from Poly Haven, stored in `assets/tex` and `assets/hdri`. The caption font is Lilita One, under the OFL licence.

You may see `Draco is not available` or `MeshOptimizer is not available` messages. They are harmless, because the pipeline doesn't use GLB compression.

## Render an animation

```bash
node render/render.mjs web/demo_character.html out/demo --scale 0.5   # fast preview (540x960, about 35 s)
node render/render.mjs web/demo_character.html out/demo               # final 1080x1920 (about 95 s for 8 s of video)
node render/render.mjs web/test_shot.html out/test --audio voice.wav  # with a voiceover muxed in
```

The output is written to `out/<name>/video.mp4`, and each frame is saved in `out/<name>/frames/`.

### Short #1, the full video

```bash
python3 tools/make_short01_audio.py ../short01/voiceover.wav out/audio     # music + SFX made in code, mixed under the voice
node render/render.mjs web/short01.html out/short01 --audio out/audio/mix.wav
node render/stills.mjs web/short01.html out/stills --scale 0.4 --frames 100,560,1000   # quick look at chosen frames
```

A full 1080x1920 render takes about 4 s per frame (about 70 min for 35 s). Running three slices at once with `--start`/`--frames` brings that down to about 20 min.

To watch an animation live in a browser, run `npx serve .` from inside `pipeline/`. Then open `http://localhost:3000/web/demo_character.html`.

## Look at the characters in Blender (desktop app)

1. Open Blender and switch to the **Scripting** tab at the top.
2. Click **Open** and choose `pipeline/blender/build_characters.py`.
3. Press **Run Script** (the ▶ button). A new **Cast** collection appears, holding brother, mia and man. The script never deletes any of your objects.
4. To change a character, edit the `CAST` dictionary at the top of the script. You can change:
   - colours (written as normal sRGB values from a colour picker)
   - hair: `long` and `tufts` are sculpted locks, while `messy`, `pigtails` and `short` are blocky
   - hat: `beanie`
   - skirt colour, shoe colours, bow
   - shirt `print`

   Then run the script again. It re-exports `assets/<name>.glb`, and every shot picks up the change. To check the result, render `web/preview_cast.html`.

## Make a new animation

1. Copy `web/demo_character.html` to `web/my_shot.html`.
2. Load the characters: `const bro = await loadCharacter(scene, 'brother');`.
3. Write each character's **track**, which is its whole performance as timed segments:
   ```js
   const broTrack = [
     { from: 0.0, to: 2.4, clip: 'walk', path: [[-2.6, 1.2], [-0.5, 0.4]], face: 'happy', linear: true },
     { from: 2.4, to: 3.6, clip: 'wave', at: [-0.5, 0.4], heading: 0.35, face: 'happy' },
     { from: 4.6, to: 5.6, clip: 'scared', at: [-0.5, 0.4], heading: 0.35, face: 'shocked' },
   ];
   ```
   Clips crossfade into each other automatically, over 0.2 s.
4. In `update(t)`, call `performTrack(bro, broTrack, t)`. Then pick a camera move for each time range.
5. Render with `node render/render.mjs web/my_shot.html out/my_shot`.

## Toolkit reference (`web/lib/roblox.js`)

| What | Names |
|---|---|
| Body clips | `idle`, `walk`, `run`, `wave`, `scared`, `lookAround`, `jump`, `sit` (add more to `CLIPS`) |
| Faces (`setFace` or a track's `face`) | `neutral`, `happy`, `scared`, `shocked`, `asleep`, `creepy` (add `glow: 1` for glowing eyes), `relieved`, `crying` |
| Camera moves (`cam.*`) | `pushIn`, `snapZoom`, `tiltUp`, `orbit`, `follow`, `shake`. These match the competitor camera grammar: push-in by default, snap zoom for shocks, tilt-up for reveals, orbit for twists, and handheld shake for panic |
| World | `createStage`, `daylight`, `baseplate` (studded Roblox floor), `brick` (props), `loadSet('bedroom.glb')` |
| Output | `mountShot({ duration, update, composer })` makes the page renderable frame by frame |

The rig is R6 style. Each body part's pivot sits at its joint, and characters face +Z. A negative `rotation.x` swings an arm or leg forward.

## Files

| Path | What it does |
|---|---|
| `blender/build_characters.py` | Builds the cast (brother, mia, man) and exports a GLB for each |
| `blender/build_bedroom.py` | Builds the bedroom set for Short #1 |
| `blender/build_monster.py` | Builds "the Watcher", a sculpted pale horror monster (`assets/watcher.glb`) |
| `blender/build_props.py` | Builds props: pumpkins, a jack-o'-lantern, a lantern, a flashlight, a trash can, a tire swing, a gnome, a ball and a crate (`assets/props.glb`) |
| `tools/make_prints.py` | Draws printed clothing (hoodie, cardigan) used as torso decals |
| `web/lib/look.js` | Competitor-quality look kit: HDRI lighting, PBR textures, AO, depth of field, bloom, grade, pop captions, foliage, string lights, power lines, flashlight beam, falling leaves, props |
| `web/sample_backyard.html` | 4 s quality sample: dusk backyard, both kids, the Watcher, a flashlight |
| `web/preview_cast.html` | Turntable to check the characters after you edit them |
| `tools/make_faces.py` | Draws the 8-expression face atlas |
| `web/lib/roblox.js` | Reusable animation toolkit |
| `web/demo_character.html` | 8 s demo: walk, wave, look around, scare, jump, run |
| `web/test_shot.html` | 4 s horror look test for Short #1 (mirror scene) |
| `render/render.mjs` | Headless renderer that turns a page into PNG frames, then an MP4 |
| `render/stills.mjs` | Renders chosen frames of a page as PNGs, for quick checks |
| `web/short01.html` | Short #1, full 35 s video: 26 shots timed to the voiceover (shot list at the bottom of the file) |
| `web/short01/sets.js` | Short #1 sets: Mia's bedroom, the hallway of covered mirrors, the bathroom, the town and Mia's house |
| `web/short01_words.js` | Caption timings for Short #1 (one word at a time; yellow keywords, red scary words) |
| `web/lib/mirror.js` | Magic mirrors: real reflections, ripples, things that exist only in the reflection, creepy reflection doubles |
| `web/lib/fx.js` | Horror FX: lightning, rain, a sheet thrown over a mirror, digital and analog clocks, lit windows |
| `tools/make_short01_audio.py` | Synthesises the music bed and every sound effect in code, then mixes them under the voiceover |
