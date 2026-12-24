# Locker Man Short: build the two characters in Roblox Studio (character stage only)

Goal: the hero (updated hair) and the Locker Man, standing in Roblox Studio, with test pictures. the owner approves the
pictures before any animation. Do NOT build the film, clips or full set in this stage.

## Folder
- Work in `Downloads\roblox_studio_locker_man`. Make it as a COPY of the kit from `Downloads\roblox_studio_always_wrong`
  (newest kit): copy only `src`, `tools`, `source`, `captions_kit` and asset sources. Leave out recordings, frames, videos.
- Never change or delete anything in `roblox_studio_always_wrong` or `roblox_studio_sample`. Save the Studio place under a new name.
- Fix the fixed folder paths in the copied tools so they point to the new folder.
- Read `STUDIO_WORKFLOW.md` in the kit first. One heavy job at a time, low priority. No purchases, no uploads to Roblox,
  no publishing, no sign-in, no new downloads.

## 1. Hero hair: Bright Glow
- Reference: `gold_glow_options.jpg`, column 3 "Bright Glow" (daylight, evening, back).
- Check first which gold the hero has now (`hair_hero_gold.png`, made by `tools/make_assets.py`).
- New texture with a NEW file name (Studio caches by name), e.g. `hair_hero_glow1.png`. Streak ramp, dark to light:
  (0.58,0.36,0.07), (0.98,0.72,0.22), (1.00,0.90,0.60). Black base stays black.
  Mask from the original texture: L = max(r,g,b); t = smoothstep(clamp((L-0.12)/0.48)).
- The streaks must stay bright when the scene is dark. Ideas: a second hair mesh on top (scaled about 1.004) showing only the
  streaks through an alpha texture, with SpecialMesh.VertexColor above 1. Test what really stays bright at night.
- Crisp only: NO halo, NO bloom, no light on the face. Black hair stays black.
- Apply it to every copy of the hero (Hero, HeroWindow, HeroMini, any others). Nothing else about the hero changes.

## 2. The Locker Man
References: `locker_man_v2_crawling.png` = the look the owner picked (head, teeth, body, claws, pose).
`locker_man_v2_standing.png` = only for the dial with the number, and the standing pose. It must be SCARY: he rejected a
cleaner monster and said "I want everything more scarier hereafter."
- About ten feet tall in the story: standing, about twice the hero's height or more; long crooked arms.
- **Head:** rusty red locker box, torn open like jaws (upper part, lower jaw, side door hanging), rivets, vents, two rows of long
  uneven dirty metal teeth, black inside, two tiny white eyes deep in the dark. The jaw opens and closes. The head tilts.
- **Neck, arms, legs:** thin, made of twisted black cable strands with knots at the joints, not smooth tubes. Two long arms, two legs.
- **Hands:** five very long curved claws with joints. Every finger can bend. He CLAPS in the story.
- **Chest:** tall rusty red locker, chipped paint, dents, vents, hinges, handle. The door opens and closes. Black inside, thin
  dark arms reaching out of the gap (show or hide them).
- **Dial:** round black combination lock dial on the chest door with a white number, 5, 4, 3, 2, 1, 0, switched from code, easy to read on a phone.
- **Chains and padlocks:** hanging from shoulders and body, brass padlocks, some dragging on the floor. They can swing.
- Best method: real meshes made in Blender on this PC by script (twisted cables, claws, teeth, dented boxes, chain links)
  with painted rust textures, loaded through the local `rbxasset://` folder like the kit's other meshes. Not plain blocks.
- One pivot per joint: jaw, head door, head, neck, shoulders, elbows, wrists, fingers, hips, knees, ankles, chest door. Give it
  poses from code: `crawl`, `stand`, `clap_open`, `clap_shut`, `lean` (face close to the hero), `laugh` (jaw wide open).
- No part inside another by accident, no flicker from two surfaces in the same place, claws and feet touch the floor and never go through it.

## Test place
A simple dark school gym corner is enough: shiny wood floor with court lines, dark wall, one lamp from above, moonlight from a
window. Dark and scary, but the monster must be clearly visible. SENS=1, and wait 5 to 8 seconds after each light change.

## Pictures (1080 x 1920, no text on them)
1. `hero_front_day`, `hero_front_night`, `hero_back_night`: close enough to judge the streaks
2. `lm_crawl_front` with the hero small in front, matching the reference picture
3. `lm_stand` with the hero for size, dial showing 5
4. `lm_face` close: teeth and eyes
5. `lm_chest`: door half open, hands, dial
6. `lm_clap`: just before the claws meet
7. `lm_side`: crawling from the side
Look at each picture beside the references yourself, list what is worse than the reference, fix it, and take it again until it is
really close. Then make one sheet `characters_sheet.jpg`.

## Sending the pictures back
Files cannot be sent straight to the project from the PC. Publish ONE PRIVATE artifact holding the pictures as JPG files (each under
3 MB) next to a simple index page, and report its link, the honest weak points, start and finish times in IST, and where the files are.
Report back after the first Locker Man test picture too, with a realistic finish time.
