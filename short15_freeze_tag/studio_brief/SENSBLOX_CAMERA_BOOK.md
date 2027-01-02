# SensBlox camera book

How SensBlox moves the camera, and how we copy it. Read by the `camera-director` agent. The code version of every move is `pipeline/camera/sens_moves.json`.

## How this was measured (22 December 2026)

- Seven top Shorts sampled 10 to 15 times a second: The Ocean Pulls Back, Water And Fire Don't Mix, Don't Cross The Blue Line, Midnight Radio Tower, Zombies Chase Sounds, The Thunder Scares Me, Guess It Right. An eighth, A Stairway Rises, was used for the timing of single moves.
- A tracker (`pipeline/tools/camera_check/track.cjs`) follows small patches of the picture from frame to frame and works out zoom, slide, tilt and roll. It found 293 shots; 244 of them were clear enough to classify.
- The move names, and what each move is used for, come from looking at frame strips, not from the tracker.
- Limits: the tracker sees how the picture changes, so it cannot tell a zoom from a camera that travels forward. Very fast sweeps, crowds and water are often unreadable. A fast sweep between two places can hide a cut, so some "shots" are really two joined shots.

## What the numbers say

| | SensBlox |
|---|---|
| Shot length | middle value 2.5 s, half of all shots 1.7 to 3.9 s, longest ones about 8 s |
| Main direction | moving in 56%, sliding sideways 23%, pulling out 9%, tilting 8%, almost still 4% |
| Speed over a whole shot (zoom, slide and tilt together) | middle value 20% of the frame per second, half between 12 and 31 |
| Moving in | middle value 20% per second, fast ones 37 to 45 |
| Roll | usually about 1 degree per second, over 6 in one shot out of ten |
| Speed inside a shot (shots of 1 s or more) | even 43%, slows down 31%, speeds up 26% |
| Across a cut | where both sides are zooming, 74% keep going the same way (in after in, out after out) |

**This corrects our older note** that every SensBlox clip moves at one constant speed. That came from two samples a second. At 10 to 15 a second, more than half of the shots clearly change speed.

## The five rules

1. **Fast, then drift.** The signature. The camera covers the distance in the first half (often over 100% of the frame per second) and then creeps for the rest. It almost never stops dead.
2. **Or drift, then fast.** Pushes that build tension speed up and the cut comes at top speed.
3. **One camera, several beats.** Instead of cutting between two things in the same place, the camera flies, turns or tilts from one to the other.
4. **After a big move, a rest.** A wide drift, a steady push or a face. Never three big moves in a row.
5. **The ending mirrors the opening.** Water And Fire opens and closes on the same launch from the hero up to the whole world.

## Framing: distance, angle, shot length, position (24 December 2026)

the owner, about the Locker Man review: "maximum of the clips are really very close up. I don't want close up shots, but the environment should feel like the viewers are in there." And: "Not only camera movements, we should also compare the camera angle, camera length, and positioning, everything."

SensBlox = 59 shots of A Stairway Rises, judged by eye from start, middle and end pictures. Locker Man v1 = one middle picture per clip, by eye. Movement comes from tracking. Treat the shares as rough.

| | SensBlox | Locker Man v1 (rejected) | Our target |
|---|---|---|---|
| Close (waist-up, or a thing filling the frame) | about 1 in 4 | about half | at most 1 in 8 |
| Wide (person under a third of the frame height, or only the place) | about 4 in 10 | about 1 in 8 | at least 4 in 10 |
| Seconds without a cut | 2.0 average here, 2.5 middle value over 7 Shorts | 1.1 average | 2 to 4 for most takes |
| Moves | 56% in, 23% sideways, 9% out, 8% tilt | 62% in, 17% sideways, 12% out, 4% tilt | mix like SensBlox |
| Speed | 20% of the frame a second | 18% | about 20% |

Speed was nearly right. A move cut off after one second in a tight frame is not felt as a move.

- **Distance:** a person is normally 25 to 55% of the frame height, feet visible. Waist-up is the closest. A giant shows its whole body, or at least head to chest with the arms.
- **Lens (our own setting, not measured from SensBlox):** wide, vertical field of view 55 to 70, with the camera standing among things. No long lens from far away.
- **Angle:** change it from take to take: low looking up, high looking down, over a shoulder, from the side. Eye level from the front is the exception.
- **Position:** the subject is centred left to right and may stand low in the frame, with the world above.
- **Depth:** three layers in each frame: something near the lens, the subject, the place behind. Never a black wall behind the subject.
- **Length:** clips from the clip timer are beats, not cuts. Join 2 to 4 beats in the same place into one camera take. The clip numbers stay for corrections.

## Every take is a small hook (24 December 2026)

the owner likes the first shot and the camera of N0vix, "The Last Kid Left in Simon Says" (uwMP_ml5frQ), and wants every shot to work like a hook. Looked at: 0 to 36 s, pictures every 0.25 to 0.5 s.

- **Its first shot, 0:00 to 0:02.6, no cut:** the monster gallops sideways on all fours, whole body in frame, with the camera beside it. Then it turns away and runs off while the camera rises and shows the town and its clock tower. Creature first, place second.
- **Next:** a low 1 s shot as it stands up through an arch, then a high wide of about 2 s with the crowd in a ring around it.
- **Size:** the monster and the crowd are in the same frame most of the time.
- **Movement:** slow sideways circling in the crowd shots, quick short slides between them.

Rule for us: something already moves on the first frame, and each take shows one new thing before it ends (a reveal, a turn, a danger behind somebody). Vary the strength: a quiet shot after a loud one. Copy the camera idea, never the set, creature or story.

## Which feeling gets which move (27 December 2026)

**Do this first, for every take.** Name the feeling, then choose the move from its row.

the owner, 27 December 2026: "at what emotion he uses that camera movement. That's the main thing."

181 shots of 6 Shorts were labelled with the feeling of the line and the camera move under it: A Stairway Rises (all 59 shots), Guess It Right (to 2:16), Water And Fire Don't Mix (0:00 to 0:49 and some later shots), The Ocean Pulls Back, Zombies Chase Sounds (to 0:46) and The Radio Tower (single sightings). Every shot is in `camera_lab/sensblox_emotion_shots.csv`; the same table as data is `pipeline/camera/sens_emotions.json`.

### The four things he does

1. **The feeling sets the speed.** Love, a face-off and sad acceptance are slow and long (1 to 13%/s, takes of 3 to 13 s). Shock and discovery are fast (24 to 42%/s).
2. **The camera changes on the word where the feeling turns**, not at the end of the sentence. "Then the volcano woke up" goes from 6 to 98%/s inside one shot.
3. **Distance is loneliness, a low camera is threat.** He becomes a dot when nobody hears him; the monster is seen from the ground.
4. **In a face-off the camera waits.** Both of them stay in one frame and the camera hardly moves (1 to 6%/s, up to 13 s). It pushes in only on the deciding line. This is the closest match to our game table scenes.

### The table

"Works against it" is our own judgement: moves that would fight the feeling. The other columns come from the shots.

| Feeling | Shots | First choice | Also fits | Works against it | Speed %/s | How the camera behaves | Where to see it |
|---|---|---|---|---|---|---|---|
| **wonder** | 21 | one_take, tilt_up_to, worm_push, rise_over, wide_drift | push_steady, dive, launch_back, fly_in_settle, pull_reveal, truck_past, magic_push, go_through | crash_in, face_drift | 9 to 34 | Start on something small and end on the huge thing. | Stairway 0:01 the stair rises out of the sea; Ocean 0:00; Water 0:00 "there are two kingdoms" |
| **curiosity** | 11 | push_steady, over_shoulder, go_through, turn_to | tilt_up_to, truck_past, pull_reveal, fly_in_settle, pov_scan | launch_back, fly_away | 11 to 46 | Go towards the thing, or let us look over his shoulder at it. | Water 0:21 "here's the weird part"; Zombies 0:22 into the workshop; Guess 0:31 "it only comes out at night" |
| **suspense** | 16 | push_steady, wide_drift, over_shoulder, follow_behind | fly_in_settle, tilt_up_to, go_through | launch_back, top_turn, side_run | 3 to 20 | Wide and slow while he walks. When time is ticking, one short push for every word. | Guess 1:12 onto the bridge, 3%/s; Guess 1:56 "One hour, two, three", a new push every 0.6 s; Stairway 1:17 the door |
| **face_off** | 6 | wide_drift, push_ramp | over_shoulder, arc | fly_away, launch_back, side_run, truck_past, dive, go_through | 1 to 6 | Hold both of them in one frame and hardly move. Push only on the line that decides. | Guess 1:43 to 1:56 the troll thinks, one 12.9 s take at 1%/s; Guess 1:23 "Guess, it says" pushes in, 7 to 24%/s |
| **dread** | 15 | wide_drift, turn_to, rise_over, worm_push | push_steady, truck_past, face_drift, fly_away, over_shoulder | side_run, dive, launch_back, crash_in | 5 to 16 | Turn to the wrong thing, then drift slowly. No shake. | Ocean 1:08 "It was rising"; Guess 0:10 to 0:18; Water 0:15 "never mix" |
| **fear** | 11 | worm_push, over_shoulder, boom_to_top, push_ramp | go_through, sink_through, wide_drift, follow_behind, face_drift, push_steady | launch_back, arc | 4 to 16 | Low and close to the danger, he is small under it. Nearly still if he is hiding. | Ocean 1:43 "taller than the cliffs"; Guess 1:39 into the open mouth; Radio Tower 0:52 surrounded, from above |
| **panic** | 5 | side_run, launch_back, go_through, drop_with | dive, follow_behind | face_drift, wide_drift, push_steady, magic_push | not measured | Run with them, then show how many are in danger. | Ocean 1:33 "and they ran", 1:38, 1:47; Radio Tower 1:15 the climb |
| **surprise** | 6 | crash_in, tilt_up_to | push_steady, wide_drift, truck_past, pull_reveal, turn_to | face_drift | 24 to 42 | A sudden fast move exactly on the word, after something calmer. | Ocean 1:01 the shell; Guess 1:07 "Then nothing"; Water 0:59 "the volcano woke up", 6 to 98%/s |
| **lonely** | 4 | fly_away | truck_past, pull_reveal, wide_drift | crash_in, side_run, push_ramp | not measured | Leave him behind until he is a dot. | Ocean 0:58, 1:03, 1:19 "Nobody heard me" |
| **sadness** | 8 | push_steady, push_ramp, go_through, fly_in_settle, follow_behind | over_shoulder, face_drift | launch_back, side_run, dive, one_take | 9 to 33 | One move into the empty place or towards the hurt face, faster on the words that hurt. | Stairway 0:33 grandma's empty house, 0:39 "I never said goodbye"; Guess 0:21 mom is ill, 1:07 the lantern |
| **love** | 23 | push_steady, wide_drift, face_drift | arc, fly_in_settle, magic_push, follow_behind, go_through, worm_push, push_ramp, top_turn | launch_back, crash_in, side_run, dive | 2 to 13 | The calmest camera: one long slow take, 3 to 9 s, both of them in frame. | Stairway 0:45 to 1:02; Water 0:40 dad's saying at dinner, 9 s at 7%/s; Guess 0:54 mom's lesson |
| **goodbye** | 9 | wide_drift, truck_past, fly_away | arc, tilt_up_to, push_steady, follow_behind | crash_in, launch_back, side_run, dive | 8 to 14 | Slide past or drift, then stay behind while it leaves. | Stairway 1:45 to 1:59 |
| **understanding** | 6 | face_drift, top_turn, sink_through | push_ramp, fly_away, push_steady | side_run, launch_back, crash_in | 10 to 20 | Camera nearly at rest on the face, then one move that shows what he understood. | Stairway 1:32 to 1:37; Water 1:14 "That's when I understood", then down into the ground |
| **mocked** | 8 | turn_to, truck_past, push_steady | face_drift, over_shoulder, crash_in | launch_back, rise_over, top_turn, worm_push | 3 to 24 | Turn or slide to the people who laugh, then a slow push on him taking it. | Ocean 0:38 "most boring hobby"; Zombies 0:43 "Everyone laughed"; Water 0:36 the puddle, 0:39 "mud boy" |
| **joke** | 12 | truck_past, detail_in, fly_in_settle | arc, push_steady, go_through, tilt_up_to, wide_drift, face_drift | launch_back, top_turn | 7 to 30 | Set it up with a slide, land on the punchline and leave it alone. | Water 0:07 to 0:13 marshmallows and umbrellas; Ocean 0:18 to 0:20 "It was full of sand"; Zombies 0:14 the sign |
| **joy** | 6 | arc, rise_over, side_run, follow_behind | fly_in_settle, launch_back | face_drift, crash_in | not measured | Move with them: circle, run or rise. | Stairway 0:38 "dance badly in the kitchen"; Zombies 0:34 skateboard ramps; Ocean 0:16, 0:51 |
| **determination** | 10 | fly_in_settle, arc, tilt_up_to | side_run, pull_reveal, push_steady, fly_away, push_ramp | top_turn, sink_through | 16 to 24 | Arrive on him and stop on his face or his goal. | Guess 0:18 "so I volunteer"; Zombies 0:32 and 0:41; Stairway 1:21 |
| **triumph** | 4 | turn_to, wide_drift, top_turn | push_steady, rise_over, launch_back, tilt_up_to | side_run, face_drift | 4 to 10 | First the cause, then a wide, calm look at the enemy beaten. The camera does not celebrate, the picture does. | Guess 2:07 to 2:16 the sunrise turns the troll to stone, 13 s at 6%/s; Ocean 1:53 the rescue |

### What this is not

Feelings were judged by eye from the line and the picture, not measured. Lonely, triumph, panic, surprise, joy, understanding and face-off rest on 4 to 6 shots each, so treat them as good hints. Speeds come from Stairway, Guess It Right and Water And Fire only.

## Fitting our clip length

SensBlox shots are about twice as long as the 1.2 s clips our clip timer plans (Baseplate's pace). Two ways to fit a move:

- **Let one move cover 2 or 3 clips** when they happen in the same place. The words change, the camera keeps flying. This is closest to SensBlox.
- **Play the short version** (`part: "short"`): only the best stretch of the move, at its normal speed. Do not squeeze a whole 2.4 s move into 1.2 s.

`one_take`, `launch_back` and `boom_to_top` always need more than one clip.

## The 28 moves

A is who or what the shot is about. B is the second thing, for moves that travel or turn.

### Openings

| Move | What the camera does | Use it for | Seconds | Seen in SensBlox |
|---|---|---|---|---|
| **Launch back** `launch_back` (needs A and B) | Starts close on the hero from above, holds a blink, then shoots backwards and up until the whole world fits, and settles into a slow drift. | Line 1 ("In this world..."), and again on the last line so the ending mirrors the opening. | 2.4 to 4.6, usually 3.2 | Water And Fire 0:00.0, Water And Fire 1:56.6, Ocean Pulls Back 1:37.6 |
| **One-take flight** `one_take` (needs A and B) | Drifts over the hero's shoulder, takes off across the place, swings round and lands on the second subject. No cut. | Line 1 or a rule that needs two places ("the ocean pulls back... and you can walk on the bottom of the sea"). | 5 to 8, usually 6.5 | Ocean Pulls Back 0:00.0 |

### Places and big things

| Move | What the camera does | Use it for | Seconds | Seen in SensBlox |
|---|---|---|---|---|
| **World drift** `wide_drift` | A big wide that slides gently sideways while creeping in. Never frozen, never busy. | The rest beat after a fast move: a place, a horizon, a crowd, the giant thing standing there. | 1.8 to 4, usually 2.4 | Ocean Pulls Back 0:14.1, Ocean Pulls Back 1:16.1, Water And Fire 0:01.6 |
| **Rise over** `rise_over` (needs A and B) | Holds on a near object (sign, wall, rock), then climbs over the top of it and shows what is behind. | Reveal lines: "where the sea comes home", a sign's rule and then the danger it is about. | 1.6 to 3, usually 2.4 | Ocean Pulls Back 0:25.2, Ocean Pulls Back 0:15.9, Water And Fire 0:16.0 |
| **Truck past** `truck_past` | Slides sideways at one speed. Things close to the lens sweep past, far things barely move. | Lists ("a new bike, a new phone"), rows of people, ships, shop shelves. | 1.4 to 3, usually 2.2 | Ocean Pulls Back 0:55.7, Water And Fire 0:10.2 |
| **Dive** `dive` | Straight down from above, falling and turning. | Pits, wells, spirals, stairs, a boat in a whirlpool; "all the way down". | 1.4 to 2.6, usually 2 | A Stairway Rises 0:13.2, Ocean Pulls Back 1:48.6 |
| **Top-down turn** `top_turn` | Looks straight down and turns slowly while pulling away. | Trapped heroes, crowds, a tiny person in a huge place. | 1.5 to 3, usually 2.2 | A Stairway Rises 1:40.3, Ocean Pulls Back 1:52.7 |
| **Look-up push** `worm_push` | From the ground, looking up, creeping in with a slight lean so the thing towers over us. | Anything giant: tower, monster, wave, gate. | 1.6 to 3.4, usually 2.4 | Ocean Pulls Back 1:43.4, A Stairway Rises 0:09.4 |
| **Sink through** `sink_through` (needs A and B) | Starts above the surface looking across it, then drops straight through (water, ground, floor, clouds) and finds what is underneath. B = the thing below. | Two worlds, one above the other; secret places; "under the arena...". | 1.8 to 3.6, usually 2.6 | Blue Line 0:00.0, Water And Fire 1:14.8 |

### On the hero

| Move | What the camera does | Use it for | Seconds | Seen in SensBlox |
|---|---|---|---|---|
| **Fly in and settle** `fly_in_settle` | Starts far and low, swoops to the subject in the first half while swinging round it, then almost stops and drifts. | The workhorse. Any new person, prize or clue named in the line; land exactly on the key word. | 1.6 to 3, usually 2.2 | Ocean Pulls Back 0:18.4, Ocean Pulls Back 0:05.4, Water And Fire 0:04.8 |
| **Push that speeds up** `push_ramp` | Creeps in, then keeps getting faster until the cut. The cut lands at top speed. | Rising worry, "and then...", the line before a reveal. | 1.4 to 2.8, usually 2 | A Stairway Rises 0:23.2, A Stairway Rises 0:39.1, A Stairway Rises 1:41.9 |
| **Steady push** `push_steady` | One even push with a small arc. Already moving on the first frame, still moving on the last. | Talking beats, reactions, short lines under 2 seconds. | 1.2 to 2.6, usually 1.8 | A Stairway Rises 0:42.0, Water And Fire 0:28.8, Water And Fire 0:34.0 |
| **Crash in** `crash_in` | From tiny to waist-up in half a second, then a short drift. | Coming back to the hero after a wide; a shock; "until...". | 0.7 to 1.4, usually 1.0 | Ocean Pulls Back 1:00.8, Water And Fire 0:34.6 |
| **Pull-back reveal** `pull_reveal` (needs A and B) | Backs away from the hero quickly at first and lets the huge thing behind him come into frame, then drifts. | "...and it was a giant whale bone", the size joke, the hero finding out where he really is. | 1.8 to 3.4, usually 2.4 | Ocean Pulls Back 0:53.3, Ocean Pulls Back 0:33.2, A Stairway Rises 1:20.9 |
| **Fly away** `fly_away` | Leaves the hero behind, climbing and backing off until he is a dot, then hangs there. | Loneliness, distance, time passing: "I walked further than anyone". | 1.8 to 3.6, usually 2.6 | Ocean Pulls Back 0:58.1, Ocean Pulls Back 1:03.3, Ocean Pulls Back 1:19.0 |
| **Arc** `arc` | Circles about a fifth of the way round the hero, quick for the first two thirds, then easing into a slow drift. The background streams sideways. | Thinking, deciding, power building up, two people face to face. | 1.6 to 3, usually 2.2 | Ocean Pulls Back 0:18.2, Water And Fire 1:26.6, A Stairway Rises 0:37.6 |
| **Face drift** `face_drift` | Waist-up and almost still, only a slow creep in. The face does the acting. | Jokes, tears, a face change on a key word. | 1 to 3, usually 1.8 | A Stairway Rises 1:32.0, Ocean Pulls Back 0:36.4, Water And Fire 1:13.8 |
| **Slow awe push** `magic_push` | A smooth level push towards a face or a glowing thing. | A power switching on, a memory, something beautiful. | 1.4 to 3, usually 2 | Ocean Pulls Back 1:02.4, A Stairway Rises 1:55.3 |
| **Follow behind** `follow_behind` | Trails the walking hero from behind and above, slowly catching up. Feed it the hero's position every frame. | Walking into danger, climbing, entering a place. | 1.6 to 4, usually 2.4 | Ocean Pulls Back 0:50.8, A Stairway Rises 1:03.5, A Stairway Rises 1:49.0 |
| **Run alongside** `side_run` | Keeps level with a running hero from the side, swinging to the front. Feed it the hero's position every frame. | Chases, races, "everyone ran". | 1.4 to 3.4, usually 2.2 | Ocean Pulls Back 1:33.0, Water And Fire 1:21.4 |
| **Drop with him** `drop_with` | Goes down (or up) with the hero from above, the ground rushing in below. Feed it the hero's position every frame. | Ladders, falls, ropes, lifts. | 1.6 to 3.4, usually 2.4 | Ocean Pulls Back 1:48.6, Ocean Pulls Back 0:50.8 |
| **Detail close-up** `detail_in` | A quick close look at one object, small push, slight tilt of the horizon. A = the object, not the person. | The useless tool, a key, a number, a cracked necklace. Show it, then get out. | 0.7 to 1.6, usually 1.1 | Blue Line 1:29.0, Blue Line 0:11.0, Ocean Pulls Back 0:20.0 |
| **Boom to the sky view** `boom_to_top` | Backs off the hero at eye level, then climbs until it looks straight down and he is one dot in the crowd. | Surrounded, outnumbered, trapped in the middle: "they were everywhere". | 2.4 to 4.5, usually 3.4 | Radio Tower 0:49.8 |

### From one thing to another

| Move | What the camera does | Use it for | Seconds | Seen in SensBlox |
|---|---|---|---|---|
| **Turn to it** `turn_to` (needs A and B) | Holds on the hero, then swings off him to what he is looking at, and keeps creeping towards it. | "Then I saw it", a clue, a door, a number on a wall. Replaces a cut. | 1.2 to 2.6, usually 1.8 | Ocean Pulls Back 0:38.0, Ocean Pulls Back 1:08.2, Water And Fire 1:31.8 |
| **Tilt up to it** `tilt_up_to` (needs A and B) | Starts on the hero and tips up to the huge thing above or behind him while he slides out of the bottom. | "The volcano woke up", first look at the monster. | 1.2 to 2.6, usually 1.8 | Water And Fire 0:59.4, A Stairway Rises 0:01.1, A Stairway Rises 0:30.7 |
| **Past the shoulder** `over_shoulder` (needs A and B) | From behind the hero, slides past his shoulder and pushes on to the thing in front of him. | Hero meets the challenge: the door, the judge, the wave. | 1.4 to 2.8, usually 2 | A Stairway Rises 1:17.2, Water And Fire 0:38.2, A Stairway Rises 0:23.2 |
| **Go through the door** `go_through` (needs A and B) | Flies through an opening (A = the door or gate, B = the person or thing inside) and settles on what is inside. | Entering any new place without a cut. | 1.6 to 3.2, usually 2.4 | A Stairway Rises 0:33.0, Ocean Pulls Back 1:47.5, Water And Fire 0:40.2 |
| **Looking-through scan** `pov_scan` | What the hero sees through a scope, keyhole or camera: a level sweep that finds the target and closes in. Add the round black mask in the edit. | Spying, searching, "I counted them", the first far look at a rival. | 1.6 to 4, usually 2.6 | Radio Tower 0:35.4 |

## Cuts and joins

- **Hard cut while moving** is the normal cut. Keep the direction: a push cuts to a push, a slide right to a slide right.
- **Whip:** the camera swings away at the end of one shot and arrives with the same swing in the next. Use `applyWhip` with the same direction on both sides, about 0.17 s each. At most one in every four or five cuts; the owner has said too many transitions hurt.
- **Hidden join:** something crosses the lens (leaves, splash, a wall, a doorway) and the place has changed behind it.
- **Flash to white** only for magic or an explosion, warm and short.

## Where the owner's rules win over SensBlox

- The person or thing doing the action is in the centre. SensBlox sometimes lets the hero slide off; we only do that in the hand-over moves.
- No head filling the screen. SensBlox does go that close; our tightest framing is waist-up (`face_drift`).
- Nothing passes through walls, props or people, and nothing blocks the hero. Check with `findClear`.
- Eyes about a third of the way down, captions in the middle band, nothing important behind the buttons.
- Signs and notes start with all the text visible and only get a small push.
