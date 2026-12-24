# Short 9: build Mr. Lullaby (Night Gown) in Roblox Studio (character stage only)

Harish picked design 3. He approves the Studio pictures before any animation. No film, no clips, no full set in this stage.

## Folder
- Work in `Downloads\roblox_studio_butterfingers`, a COPY of the newest kit in `Downloads\roblox_studio_locker_man`: only `src`, `tools`, `source`, `captions_kit` and asset sources. No recordings, frames, videos.
- Never change or delete anything in the other `roblox_studio_*` folders. Save the place under a new name. Fix folder paths in the copied tools.
- Read `studio/LOCKER_MAN_GUIDE.md` (repo) and the kit's `STUDIO_WORKFLOW.md`. One heavy job at a time. No purchases, uploads, publishing, sign-in or new downloads.

## Look (references: project `short12/creatures/3_night_gown.png` front, `night_gown_back_key.png` back)
- About nine feet tall: standing, about twice the hero's height. Very thin. He must be SCARY.
- **Head:** long narrow pale mask, big black eye holes with a tiny white dot deep inside each, wide smile held by wire, two rows of thin upright metal teeth like a music box comb. The jaw can open. Torn stitched night cap with a hanging tip that swings.
- **Neck:** too long, bent like a hook, several joints, can turn the head right round.
- **Gown:** dirty yellow-white baby blanket patches, thick black stitches, ragged hem. Built as stiff overlapping panels with a small swing, not soft cloth. **Back torn open.**
- **Arms:** very long, grey, bony, one elbow too many. Always bent behind his back until the reveal. Hands with long fingers that grip the key.
- **Back:** bony spine with a round brass plate and a LARGE brass wind-up key that turns, can be pulled out, and is its own object.
- **Legs:** thin grey legs, long bare feet flat on the ground.
- Method as for Locker Man: real meshes made by script in Blender on this PC, painted textures, loaded from the local `rbxasset://` folder. One pivot per joint. Nothing inside another part, no flicker.

## The music box
Dark old wood, brass edges, open lid with twelve pegs in a ring (the last with a name plate LILY), a brass comb with one tooth snapped off. A tiny wooden dancer that fits the pegs. Big enough to read on a phone in a kid's two hands.

## Poses from code
`walk_jerk` (step, stop, step), `stand`, `lean_down` (face close to Lily), `smile`, `freeze` (one foot up), `wind` (hands turning the key, seen from behind), `head_round`, `reach` (arms swing round, one finger out), `statue`.

## Pictures, 1080 x 1920, plain ground and grey wall, head centre on y 480
1. `front` with hero and Lily small in front  2. `face`  3. `side`  4. `lean_down` over Lily  5. `back_wind` with the key  6. `reach` one finger to hero's nose  7. `box` open, with the LILY plate
Compare each with the references, list what is worse, fix, take again. Then one sheet `lullaby_sheet.jpg`. Nothing of the hands or key may show in pictures 1 to 4.

## Sending back
One PRIVATE artifact with the JPG files (each under 3 MB), its link, honest weak points, start and finish times in IST.
