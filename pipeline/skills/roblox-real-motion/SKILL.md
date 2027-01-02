---
name: roblox-real-motion
description: Use when planning, animating, filming or checking any Roblox Studio Short, so people, faces, gravity, wind, hair, birds, backgrounds and camera move like imzuppo.
---

# Real motion style (learned from @imzuppo)

Makes our Roblox Studio Shorts move and look like @imzuppo's: characters, faces, backgrounds, sceneries, camera, and real gravity for everything that falls.

**What stays ours, always:** our captions, our background song, our voice settings, our family and our stories. Never copy his people (crown hoodie), places, stories, words or logos. Learn HOW it moves, not WHAT it shows.

**How sure each number is:** [M] = measured on his pictures, [E] = read by eye, [G] = our guess. Status 2 Jan 2027: filmed in Roblox Studio on HP HK (Short 18 sample 2, 10.3 s). Harish: "this looks way better. Add this to our skills." Not tested in Studio and not approved yet: moving trees and grass, sinking in water, the big scenery recipe.

Sources: six of his Shorts, mainly train lbKDfiNy6J0 (23M), Whatever You Bury nyHcMWtp4-A, WINGS or GILLS bofZk0-i-EI, Every Man Disappeared mcfMXMbffdM.

## Order of work
1. Read the project's newest rules first (camera, captions, song, voice, final checks). Harish's rules win over this style; see "Where his style and our rules differ".
2. For each clip write one line: who moves, what falls or swings, what moves in the background, the face on each key word, the camera move.
3. Compute all motion with the code below into the film data, one finished position per picture, 30 a second. Never use Roblox physics or TweenService for the film: every picture must be repeatable.
4. Run the checks at the end on the numbers, then film one 2 second test, put it beside his Short, then film the rest.

## 1. Real gravity (the most important part)
- Everything that falls speeds up at **6.5 hero heights per second²** [M, 6.3 to 6.8 from a cliff jump]. Our boy is 5.6 studs high, so **36 studs/s²**. NOT Roblox's 196.2, which looks far too fast at this size. Same number for people, stones, cups and bags, in every scene.
- Fall times: 1 stud 0.23 s, 3 studs 0.41 s, 5.6 studs 0.55 s, 11 studs 0.78 s, 22 studs 1.10 s. If a clip is too short for the fall, start it already falling (use a start speed) or cut the height. Never speed gravity up.
- A thrown body flies a curve, tumbles about 3 turns a second with loose limbs [E], lands, keeps about 0.37 of its speed in the first bounce [E], bounces lower each time, slides or rolls on, then rests. Nothing stops dead in the air or on the ground.
- Light flat things (petals, paper, leaves, feathers) fall slowly and swing sideways, each one different [E].
- Into water: the body disappears at the surface, a small splash, white rings widen for about 1 s [M]. After that heavy things slow down hard and sink steadily; wood bobs up and floats [G, physics].
- A hanging thing that is let go, a hat blown off, a dropped cup: same gravity, no exceptions.
- In the fall itself arms, hair and clothes trail upward, because they come late.

## 2. How bodies move
- Turning head and body takes about 0.3 s; the head leads, arms follow a few pictures later [M].
- Calm walk: left plus right step about 0.87 s, clear knee bend, slight lean forward, hair swings [M].
- Stomp: foot up 0.40 s, down 0.13 s. Body squashes a little, picture shakes and the lamp sways, all gone after about 0.25 s. The other person reacts just AFTER the hit [M].
- Lying down about 0.8 s, arms land last [M].
- Every move: tiny wind-up, fast middle, slightly too far, settle. Never the same speed from start to end.
- Nobody is ever frozen. Someone who only listens still breathes, blinks and shifts.
- Hair, skirts, strings, braids, lamps and ears follow EVERY movement, a little late, and swing out. See part 6.
- Poses are big and clear: arms wide, leaning, one knee high.

## 3. Faces
- Flat black-line drawing on the head, slightly uneven like a pen.
- Eyes: white ovals with thin black ring, about 0.23 of head width; angry 0.3 wide and flatter. Pupil tiny, 0.2 of the eye, white dot in it.
- Mouth SMALL most of the time (0.1 to 0.25 of head width), often off centre toward the side he looks to. HUGE only at the peak.
- Scream: mouth about half the face high, two rows of teeth, tongue; eyes shrink to dots beside the mouth; the whole head swings 5 times a second, side ±4 % of picture width, up ±1.5 % [M].
- Talking: new mouth shape about every 0.1 s [M], only while that person speaks.
- Blink: half, shut, half, open in 0.2 to 0.27 s [M]. Different times for each person.
- The expression changes ON the key word, within 2 pictures [M]. The face slides over the head toward where he looks.

## 4. Characters
Use the one locked character style of the project (our family: teal jacket, pure white skin, black hair with gold streaks).
- Plain boxes, flat sides, small soft edges. NO modelled wrinkles or folds. Folds only painted, very soft, 5 to 10 % darker, few.
- Arm = one long box to the hand; the end is skin colour. No fingers. Knees and elbows bend as a smooth tube with no gap.
- Head about 0.63 of torso width, no neck. Skin one colour, dull, no pores.
- Hair: chunky modelled locks with fine painted strands; casts a shadow on the forehead.

## 5. Backgrounds move in every picture
- Grass and leaves sway all the time, each blade group at its own moment. Sea shimmers, rings travel.
- Clouds stand still inside one clip [M].
- People in a crowd each do their own thing at their own time. Never one shared loop.
- Anything that passes (train, bird, wave) goes on moving behind the talking person.
- Background slightly soft when the camera is near a person; sharp in wide views.

## 6. Everything that hangs: real gravity and real wind (Harish's rule)
"Everything which hangs should act with gravity and air." Towels, flags, ropes, hair, skirts, strings, lamps, signs: none of them may hang stiff or swing like a board. **Only exception: what the story freezes** (a person whose shadow is stood on). Hold those at the last picture before the freeze, and go on from there afterwards; everything else keeps moving.
- **One wind for the whole place.** Cloth, flags, hair and leaves ask the same `wind(t, place)`, so a gust arrives at one after the other. Calm moments and gusts, never one even back and forth. Filmed with speed 10.5 studs/s, direction (.55, 0, -1) = toward the camera; 8.5 looked too calm.
- **Towels and flags** are real cloth: a grid of points held only at the pegs, gravity 36, folds running through them. Towel weight 1, flag .5 to .7. Start the calculation 2.5 to 3 s earlier so the cloth already moves in the first picture. The rope sags and swings a little too. Keep .5 stud between two towels and check that they don't touch.
- **Hair:** 8 root points round the head, each a swinging spring driven by head movement, head turn, body steps and wind. Starts just after the head, goes past, settles in about 1 s. Filmed with gain 2.0, blow 1.1, damp .20 (short curly hair gain 2.6); largest swing boy 30°, curls 24°, long hair 20°. Hair near the root stays, tips move most. It never goes into the head: inward at most 4°, and keep each point's distance from the head.
- **Skirt:** the same way from the waist, largest swing 13°, never through the legs.
- **Birds** flap, glide for .45 to .9 s, flap again, lean into curves, rise and sink. Never a straight line, never stiff wings. Beats a second: gull 3.1, pigeon 5.6. The outer half of the wing comes later than the inner half. The body bobs against the beat.
- **In Studio:** everything that bends gets its OWN MESH FILE PER PICTURE, and only the piece of this picture is shown. Meshes built inside Studio cast no shadow. The 10 s sample needed 988 files, 350 MB; check free space first.

## 7. Scenery recipe
Always five layers: something near the camera, the person, a middle place, far land, sky.
- Big view: camera high on a hill. Near: rocky slope with grass patches and loose brown stones. A road or rail curves from the near corner into the depth. Then town with many small houses and one landmark, forest made of thousands of trees, a lake, very large misty mountains with a band of cloud across them.
- Cliff: tall dark angular rock pillars of different heights, sea at the foot, thin strip of sky.
- Room: wooden floor and ceiling with beams, warm lamp, shelf with things, dark blue evening in the window.
- No empty ground, no single-colour hills, no repeated tree in a row.

## 8. Light and colour
- ONE sun or one main lamp, clear shadows with soft edges, warm side and bluish shade side.
- Sky deep saturated blue at the top, lighter at the horizon.
- Strong contrast. His whole picture, 0 to 255 [M]: mean about 85 to 98, darkest 5 % about 6 to 21, brightest 5 % about 178 to 184. Ours is brighter and approved like that, see part 13. Not pale, not grey.
- Danger: the whole scene in one colour family (orange, red or cold blue).

## 9. Camera
- His camera almost never rests: about half of the clips push in, some slide or pull out, few stand still [M]. Usual speed 15 to 27 % of the picture width per second.
- Often low and a little tilted (up to about 5°), from the floor for a stomp, from high for scenery.
- It flies WITH a falling or thrown person in one take (train Short 6.07 to 8.9 s).
- Clip length: middle about 1.1 to 1.4 s, longest 3.6 to 10 s [M].

## 10. Where his style and our rules differ (ours win)
| His | Ours |
|---|---|
| A cut about every 1.1 to 1.4 s | Same place = one gliding camera, no cut. Use his rhythm as a NEW ANGLE or close moment inside the glide; cut only when the place changes |
| Very close faces | Person at most about 48 % of picture height in close moments |
| Glow, smoke and haze in fire and ferry scenes | No glow spreading and no haze over the picture |
| Hair and things sometimes pass through bodies | Never |
| His captions, music, voice | Ours |

## 11. Motion code
The code is kept as files, so every thread uses the same tested version. Take them from the project files `/mnt/project-files/imzuppo_style/skill/`. If that folder is not there: GitHub harishvasu10/roblox, branch `claude/project-thread-gg9u6q`, folder `pipeline/skills/roblox-real-motion/`. Read a file before running it. Both need only numpy.
- `motion.py`: gravity, throws, bounces, sinking, stomp, scream, blink, walk, petals. Lengths in HERO HEIGHTS: multiply by 5.6 for studs. y is the lowest point of the thing above the floor.
- `wind.py`: wind, rope, cloth, hair, bird. Lengths in STUDS. Front of a person = -Z.
- `check_motion.py`, `test_motion.py`, `test_wind.py`: run the two tests after every change; all lines must say OK.
- `studio_way/`: `bake18.py` (writes one mesh per picture) and `Play18b.luau` (shows it in Studio), as used for the sample. They belong to Short 18: names, places and folders must be changed for another Short.

If the files can't be reached, write the code again from the numbers in this skill: fall = start speed x t + half of 36 x t² studs; hair = spring of 2.2 swings a second with damping .20, driven against the head's acceleration, plus wind.

Use:
- Cup falls off a 2.4 stud table: `throw((0,2.4/5.6,0),(.3,0,0),1.5)`
- Boy thrown off something 11 studs high: `throw((0,11/5.6,0),(1.2,.6,0),3)`; camera follows the returned positions.
- Stone in the sea: `sink(2,3)`; log: `sink(2,3,density=.5)`; the splash picture is the second value.
- Lamp or string, simple: `follow(head_turn_per_picture)`.
- Towel: `cloth((0,6,0),(2.3,6,0),3.2,sec,t0=film_time,pins=[1,9])` gives points and normals per picture.
- Hair: `hair(head_frames_4x4,None,roots,hang,length)` gives one turn per lock and picture, in the head's own frame.
- Gull: `bird([(-14,15,22),(-4,17,20),(5,14.5,24),(15,16.5,21)],4)` gives place, turn, inner and outer wing angle.

## 12. Checks before filming and before sending
Numbers first:
- Nothing goes below the floor or through a body, wall or prop.
- In the air the speed changes by 36 studs/s² in every fall (allow 10 %), except water, petals and things held or flying on purpose.
- No falling thing stops or changes direction without touching something.
- Feet stand still on the ground while they carry the body.
- Every hanging thing moves in every picture, except what the story freezes. Two towels never move the same way. No hair goes into the head.
- No bird flies in a straight line or with still wings for more than 1 s.
- No person is without any movement for more than 10 pictures; grass and water change in every picture.
Then the film:
- Compare neighbouring pictures of the WHOLE film for flicker and for missing, swapped or doubled pictures. Sample 2 needed 52 of 309 filmed again.
- Put 4 stills beside his: a face, a full body, a fall, a scenery. Say honestly what still differs.
- Project final checks and review gate.

## 13. What the first Roblox Studio test showed (2 Jan 2027, HP HK)
Worked: gravity 36 studs/s², apple and ball moved by `throw()`, a walk step of 0.40 s (his is about 0.43), one face per expression changed on the word, one gliding camera per place.
Had to change:
- People and set must be MESH files, or they cast no shadow.
- Textures go in through EditableImage. A plain picture address showed flat grey.
- In the yard the sun had to come more from the front.
- First sample: towels stood stiff, hair did not move, the white bird flew like an aeroplane. Fixed in sample 2, now rules in part 6.
- Fast filming gave 21 doubled or swapped pictures out of 309. Compare every picture with its neighbours after filming, and film the wrong ones again slowly.
Code: private page https://claude.ai/artifact/8nwDnZoaVgVBkZ4jSQ9Vbk , folder `final/`, read `LIGHT.md` first. Folder paths in it are HP HK's.
Light, measured: whole picture, 0 to 255, ours mean 147, darkest 5 % 48, brightest 5 % 215; his mean 85 to 98, darkest 6 to 21. Harish said yes to the sample WITH this brighter light, so keep it as our light. Go darker only if he asks; then try it on one still first.
