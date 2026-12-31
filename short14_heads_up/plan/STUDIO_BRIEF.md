# Short 14 "Heads Up, Seven Up": studio brief (30 Dec 2026)

Folder on the PC: `Downloads\roblox_studio_short14`. Copy the needed tools and models from `Downloads\roblox_studio_short13` (Egg Hunt, final state), never change the old folder. Keep PROGRESS.md, save after every step. Delete nothing outside the new folder. No purchases, uploads, publishing or sign-in.

**Approved by Harish:** script v3, Grimthumb size A (3 heroes tall), voice version 2 (170.0 s). **Order:** 30-second sample > his fixes > full review with clip numbers > his fixes > 4K. After the sample is sent, go on and BUILD the other places and the rest of the cast (one still each), but film nothing new before his fixes are in. Never start the 4K without his word.

**SAMPLE = clips 1 to 33, frames 0 to 1026, 0:00 to 0:34.2.** It needs ONE place only (the classroom, in 4 lights), Grimthumb, our boy, Penny, Lily, Jake, Sam, Mrs. Bell and 19 classmates. Build the classroom so that the whole film can use it.

Files: `heads_up_plan.md` (all clips in one table), `OPENING.md` (first 4 seconds, do this first), `heads_up_full_clips.json`, `heads_up_camera_frames.json`, `sens_moves.json`, `heads_up_words_exact.json` (captions), `SFX_CUES.md`, pictures `grimthumb_hunting_A.png` (LOCKED look and size), `2c_desk_monster_standing.png`, `2b_desk_monster_with_hands.png`.

## 0. Keep the laptop alive (Harish: "Please make sure that never happens")
Same rules as Egg Hunt section 0: `tools\guard.py` on every script, one heavy job at a time, at most 2 child processes, no script starts itself. Pause our work under 1.5 GB free, go on at 1.8; close only OUR Studio under 1.0 GB; reopen at 3.9. He uses AdsPower, YouTube and 2 or 3 tabs normally: never ask him to close anything, never stop a program we did not start. Start Studio once, no repeated restarts. Clear Studio's undo history often. A "confirm you're human" check is only for him.

## 0b. Test pictures first
If Studio updated itself: copy our models and textures into its new folder. One test picture of the hero, compare with `family_LOCKED.jpg`: hair, gold streaks, white skin, face, teal jacket.

## 1. Grimthumb: match grimthumb_hunting_A.png
- **Size:** in the hunting pose 3.0 H high (H = standing hero), about 2.3 H wide without arms. One size in the whole film.
- **Body:** a crooked tower of old school desks and chairs, stacked, legs sticking out. Worn dark red painted wood, scratches down to the bare wood, rounded thick edges, brass screws, steel tubes. MATTE. (The raincoat later is glossy bright red: never let the two look alike.)
- **Arms:** six long violet wrinkled arms with real elbows, mottled skin, human hands with four long fingers and one HUGE thumb each. Four carry him, two are free. They step only on floor, walls, ceiling and free desk corners.
- **Face:** under the lid of the front desk. The lid is his upper jaw and brow. Six wet lime green eyes in two rows, each moves and blinks alone, dark slit pupils. Broken yellow pencil teeth of different length. Crisp eyes, no glow haze.
- **Character:** quiet, patient, polite, careful like a doctor. He is not hunting, he is searching. Slow and exact, never angry, he puts everything back. That politeness is what makes him creepy.
- **Moves:** `thumb_swing`, `press` (thumb sinks, hold exactly one count per word, lifts), `listen` (head tilts to the thumb, eyes close one by one), `desk_climb`, `squeeze_door` (tower turns sideways, chairs fold in), `mitt_off`, `hush`. Later: `chest_tap`, `window_look`, `shake_coat`, `fold`, `swallow`, `pretend_pile`.
- **Secret:** during the day he IS the pile of red desks in the back corner (window side). Whenever he walks about, that corner is EMPTY. Never point at it.

## 2. Cast (all different: skin, hair, size, clothes)
- **Our boy (Peeker):** approved family model, teal jacket, white skin, black hair with gold streaks.
- **Lily:** strong, brown skin, short black afro puffs, orange basketball shirt, a plaster on one knee. Tough grin.
- **Jake:** round, light tan skin, ginger curls, blue dungarees, two huge oven mitts, cream with red stars. Very proud.
- **Sam:** thin, dark skin, round yellow glasses, green hoodie, warm smile.
- **Penny:** neat blonde bob, pale peach skin, white blouse, grey skirt, red bow, RED RUBBER BOOTS. A perfect smile that always comes one second after everybody else's. Never blinks. No other sign.
- **Mrs. Bell:** tall, silver-brown bun, glasses that catch the light, plum cardigan. Sweet smile, in every clip her hands are behind her back or hidden. Never show her thumbs.
- **19 classmates:** different hair, hats off, sweaters in muted colours (no teal, no bright red, no violet: those belong to the hero, Penny and Grimthumb).
- Later: kid from 1985, coat.

## 3. The classroom (fixed floor plan, H = hero height, x right and z away as seen from the board)
- 8 H wide (x -4 to 4), 10 H deep (z 0 to 10), 4.2 H high. Ceiling with lamps in 3 rows.
- **Front wall z = 0:** green board in the middle, clock above it. The camera may stand behind this wall; then the wall is hidden.
- **Left wall x = -4 (from the board):** door at z 1.2, 1.1 H wide, 1.7 H high, opens inwards; light switch at z 2.1; then shelves, paper art.
- **Right wall x = 4:** three big windows with golden blinds. Bright day: blinds up, real view of trees, a football field and roofs. From 2 pm: blinds down.
- **Back wall z = 10:** low cabinets, globe, map, cloakroom shelf. **Back corner by the windows (x 3.1, z 9.2): the pile of old red desks.**
- **Teacher's desk** x 0.6, z 1.2. **Penny's small helper table** x -1.5, z 1.4, facing the class.
- **24 desks:** columns x -2.5, -1.25, 0, 1.25, 2.5; rows z 2.8, 4.0, 5.2, 6.4, 7.6; the middle one of the last row is missing. **Our boy: column 0, row 2.** Jake left of him (x -1.25, row 2), Lily right of him (x 1.25, row 2), Sam in front of Lily (x 1.25, row 1).
- **Who is missing, every clip:**

| Clips | When | Empty chairs |
|---|---|---|
| 1 to 4 | first Friday | nobody |
| 5, 8 | first Monday | Lily |
| 6, 7 | a normal day before | nobody |
| 9, 10, 15 to 33 | second week | Lily |
| 11 to 14, 36 to 72 | after that | Lily and Jake |
| from the sunrise Monday on | end | nobody |
- Floor calm: smooth warm linoleum, clean, thin joints. Everything real: thickness, rounded edges, books, bottles, bags under the desks.

## 4. Light and colour (colour strength 15 to 22 in color_check.py; the monster must stand out from its background)
| Light | Colours | Feeling |
|---|---|---|
| Dark, 2 pm | deep teal room, thin GOLD blind stripes, violet and red Grimthumb with a soft cool edge light, green eyes | fear, but everything visible, no pure black |
| 2 pm, lamps on, blinds down | warm cream, gold stripes, long shadows | waiting |
| Bright day | clear daylight from the windows, cream walls, soft green board | safe, funny |
| Monday morning | pale peach light from low, long window shapes, slightly empty and cool in the shadows | someone is missing |
The brightest gold stripe always lies on our boy. Crisp light, no glow haze, white skin keeps its shape. Colour figures first with 4 stills and color_check.py, then film.

## 5. Camera
- Real keys from `sens_moves.json`; one take covers 1 to 4 clips without a cut. `sizeMul` is already set so that nobody is taller than 50 % of the picture. For a hand or thumb the "size" means the whole person or the whole hand with the desk, never a close-up.
- 6 of 10 shots wide, feet or desk legs visible, both sides filled. Waist-up only where the plan says `face_drift`.
- **The thing the words are about sits at x 42 to 58 % through the whole move.**
- **Grimthumb: his whole body below the 25 % line (y 480). Above it only ceiling and wall.** Eyes at 30 to 42 %. Hero eye line 32 to 37 % when he is alone. In shots of both, the hero is lower, but his face stays above y 1240 and away from the caption band y 1255 to 1370.
- Every move eases in and out over 8 to 10 pictures, no shake, change of speed under 15 % from picture to picture. Middle speed about 20 % a second, fear and suspense slower. Only clips 1 to 3 are fast.
- Two takes one after the other never show the same person from the same side and height.
- Check his switched-off moves: only SensBlox moves are allowed.

## 6. Acting
- Each clip acts out its exact words. Wind-up, action, settle. Eyes first, then head, then body. Blinks (not Penny), breath, weight.
- Lily really lifts the desk with one hand, a boy on it holds on. Jake's pencil really slips. The chalk drawing really comes down with the board. The lamps go out row by row.
- In the dark: heads lie on crossed arms, one fist up with the thumb. No head through an arm, no arm through a desk.
- Grimthumb's hands land BESIDE heads, books and bottles. Nothing falls.
- The count One, Two, Three: on each word the gold stripes dim one beat and come back. Same beat later in the film, so make it a reusable function.
- Kids never move all together and never stand stiff.
- Clip 33: he tilts his head and is quite still. It must look like listening.

## 7. Nothing goes through anything, nothing flickers (all required, none skipped)
1. Before filming, on EVERY picture (prove the test reads every picture): each person's own arms against chest, head, hair; heads and desks; thumbs and desks; six arms and tower against kids, desks, lamps, walls, door frame; mitts; chairs; camera at least 0.5 studs from any surface.
2. Same-surface test: nothing closer than 0.03 studs on the same plane (desk lids, blinds, board, paper, windows).
3. One picture filmed twice a minute apart, day and dark: identical.
4. One pass, in order. A scene changed after filming = film the whole clip again.
5. After filming: `flicker_check.py`, then every 12th picture by eye, then lines at 25 %, 42 % and 58 % over start, middle and end of every clip.
6. `node check.mjs`: speed per feeling. Smoothness report. `color_check.py`.
7. Every clip against its words and against the rules above. Fix all faults BEFORE he sees the sample.

## 8. Captions and sound
Tahoma Bold, one word at a time, baseline y 1335, spelling from `heads_up_words_exact.json`, no quote marks. Narrator and hero white, Grimthumb violet #B07CFF, Mrs. Bell pink #FF7AB8, Penny red #FF1414, Sam green #5BE36B. Voice exactly as delivered. Effects from SFX_CUES.md, 12 to 20 dB under the voice, hits up to 8 dB under. Song: our own `horror piano BG music.mp3`, 15 dB under the voice.

## 9. Order of work
1. Classroom + 4 lights, one still each. 2. Grimthumb in the hunting pose next to `grimthumb_hunting_A.png`; write what is worse and fix it. 3. Cast, one still. 4. OPENING.md: frames 0 to 154, with measured time per picture at three sizes. **Report that time at once.** 5. One still per clip 1 to 33 in a sheet; look at all of them; checks 1 to 3. 6. Film the sample at 1080x1920 with the Play mode recorder (about 1.2 s a picture on Egg Hunt) in one pass, captions, sound, small clip number in the corner. 7. Checks 5 to 7, repair, check again. 8. `Downloads\Heads Up sample.mp4` + a small copy (parts under 3.8 MB) as a private artifact for the thread.
Report after steps 2, 4, 5 and 8 with pictures, times in IST.
