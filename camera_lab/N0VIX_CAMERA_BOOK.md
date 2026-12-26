# N0vix camera book

The camera of N0vix, "The Last Kid Left in Simon Says" (youtube.com/shorts/uwMP_ml5frQ). Harish, 26 December 2026: "I want camera moments like this. Make sure to remember all the camera moments in this." It is our camera target for every Short until he picks another one. Read by the `n0vix-camera` agent. We copy how the camera moves, never the monster, the town, the shots' content or the story.

- Every shot with its numbers: `camera_lab/n0vix_shots.csv`
- The moves as data (same format as the SensBlox ones, so the same players work): `pipeline/camera/n0vix_moves.json`

## Why it feels good: it is not speed

| | N0vix | Our Short 10 v2 (rejected) |
|---|---|---|
| Seconds per shot | **1.3 on average** (1.2 in the first minute), half of them 1.0 to 1.5, longest 2.6 | 3.4 on average |
| Speed over a shot, in % of the picture width per second | middle value **13** (16 in the first minute), half of them 8 to 22 | about 21 |
| Fast shots (50 or more) | 1 in 8 in the first minute, 1 in 15 over the whole video | |
| Speed in the last third | about 75% of the first third | |
| Neighbouring shots from the same height and side | 1 of 45 (first minute) | most of them |

## The eight rules

1. **A cut on almost every phrase.** 0.6 to 2.6 s, usually 1.2 to 1.3.
2. **One simple direction per shot.** Four out of five shots push in (zoom 8 to 35% a second) with a small tilt. It never turns back.
3. **It moves on the first frame and gets slower towards the cut.** Two kinds get faster: somebody running into the lens, and the swing to a clue, where the answer comes at the end.
4. **Every cut changes size and subject.** Wide with the crowd, then the monster alone, then one person, then the clock, then wide again. Never the same height and side twice in a row.
5. **Monster and people share the picture.** Monster big on one side, people small on the other. That shows the danger without a word.
6. **No empty floor.** Heads, shoulders, statues or props fill the lower edge.
7. **Fast only for a reason.** Somebody runs, drives or strikes. The gallop, the car, the lunge, and the quick pull back when something terrible or wonderful is revealed.
8. **Calm horizon.** Lean and roll stay small (1 to 8 degrees a second), more only in the fast shots.

**The shot it always returns to:** the hero small on the left, the monster tall on the right, seen from the side (about 1 shot in 8). **The countdown prop:** the clock comes back through the whole film, and the push on it gets stronger towards midnight.

Order that comes back again and again: crowd from above, monster low, monster with one victim, the victim, the prop, crowd from above.

## The moves

A is who or what the shot is about. B is the second thing.

### The monster

| Move | What the camera does | Use it for | Seconds | Seen at |
|---|---|---|---|---|
| **Big one, small one** `big_and_small` (needs A and B) | From the side at hip height: the monster (A) fills one side of the picture, the person (B) stands small on the other. Slow push. | Every face-off and every order he gives. | 0.8 to 2.3, usually 1.4 | 0:07.6, 0:10.0, 0:19.2, 0:28.6, 1:14.3, 1:21.5, 1:29.9, 1:47.1, 2:10.5 |
| **Low monster push** `low_monster` | Hip high or lower, the monster alone at 3/4 of the frame height, push with a small tilt up. | Right after a crowd shot: him alone, his next command. | 0.7 to 1.6, usually 1.1 | 0:05.7, 0:20.4, 1:34.7, 2:06.6 |
| **Back away from him** `back_away` | On the ground in front of someone who comes at us; the camera backs off at nearly their speed. Feed it the walker's position every frame. | He steps through the arch, he walks to the next victim, a car nose at the lens. | 0.6 to 1.6, usually 1.0 | 0:02.6, 0:25.6, 0:31.6, 1:20.2, 2:44.3 |
| **Rise behind the monster** `rise_behind` (needs A and B) | From behind the monster (A) back and up over his shoulder: the victim (B) and the whole field behind appear. | One small person left, how many were lost. | 1.0 to 2.0, usually 1.5 | 0:21.5 |
| **Up (or down) the monster** `tilt_body` | Close and low, tilts from his feet to his head in one go and slows at the face. Backwards: from the shoulder down the arm to the claws. | First good look at the creature, one body part named in the words. | 0.9 to 1.9, usually 1.1 | 1:23.0, 1:26.6 |

### People and faces

| Move | What the camera does | Use it for | Seconds | Seen at |
|---|---|---|---|---|
| **Calm push** `calm_push` | Hip high in front, one slow push that starts at once and gets slower. The workhorse. | Talking lines, a person or statue shown whole. | 0.6 to 2.2, usually 1.2 | 0:15.9, 0:20.4, 0:39.0, 0:48.4, 0:53.6 |
| **Quick push to a face** `face_punch` | Waist up, eye level, a short push about twice as quick as the calm one. | A joke, a shock, a grin. At most 1 shot in 8. | 0.5 to 1.2, usually 0.8 | 0:40.3, 0:46.4, 0:49.7, 1:13.2, 1:28.5, 2:01.9, 2:29.3 |
| **Over the shoulder** `shoulder_push` (needs A and B) | Past a shoulder close to the lens (A) towards what this person sees (B). Push gets slower. | He sees the clue, the monster on the road, car lights far away. | 0.7 to 1.7, usually 1.3 | 0:26.3, 0:32.5, 0:37.5, 1:50.0, 1:52.3, 2:15.3 |
| **Feet to face** `feet_to_face` | On the ground at the shoes, tilts up the body and slows down on the face. | A strange statue, a costume, the clue in how somebody stands. | 0.8 to 1.5, usually 1.0 | 0:40.9 |

### Crowd and place

| Move | What the camera does | Use it for | Seconds | Seen at |
|---|---|---|---|---|
| **Over the crowd** `crowd_above` (needs A and B) | Above and behind the crowd's heads (A = crowd), slow push towards the monster (B). Heads at the bottom edge, no empty ground. | Where everybody stands, the rules, a new round. | 0.8 to 2.4, usually 1.4 | 0:03.7, 0:17.9, 0:23.0, 0:30.1, 0:50.5 |
| **Along the row** `row_glide` | Glides along people or statues in a line, the nearest one right at the lens. | Lists of victims, families in a queue, the size of the loss. | 0.7 to 1.6, usually 1.1 | 0:06.5, 0:36.4, 0:58.7 |
| **Pull back, he is small** `pull_back_small` | From above, backs off quickly and slows down until one person is a fifth of the frame height among many. | Alone among all the statues, a quiet end after a run. | 0.7 to 1.4, usually 1.0 | 0:35.5, 1:08.4, 1:43.4, 2:35.7 |
| **Over their heads to the front** `over_heads_to_front` (needs A and B) | From the back of the room over the desks (A = nearest listener) to the board or speaker (B). | Classroom, audience, someone performs in front of people. | 0.8 to 1.7, usually 1.3 | 0:43.7 |
| **Everybody is there** `everybody_there` | High above hundreds of people, a quick slide in that turns into a slow drift. The monster is a quarter of the height. | The start of the game, the size of the crowd. | 1.0 to 2.4, usually 1.7 | 0:54.6 |

### Fast moves (rare)

| Move | What the camera does | Use it for | Seconds | Seen at |
|---|---|---|---|---|
| **Travel beside** `travel_beside` | Level with a runner from the side, whole body in the frame, the place rushing past. Feed it the runner's position every frame. | The opening gallop, a run, anything that moves fast. | 0.8 to 2.6, usually 1.4 | 0:00.0, 0:33.8, 0:47.4 |
| **Gallop, then the town** `gallop_then_rise` (needs A and B) | One take: beside the running monster (A), he turns away, the camera stops and climbs until the place behind him (B, the landmark) stands over the picture. | First shot of the film: creature first, place second. | 2.0 to 3.4, usually 2.6 | 0:00.0 |
| **It drives past** `pan_past` | The camera stands still at hip height and swings with a car or creature that crosses close to the lens. | Escape, chase, something big passing. | 0.6 to 1.4, usually 1.0 | 0:24.6 |
| **Jerk back on the strike** `strike_jerk` (needs A and B) | Holds almost still, then jerks back in about 0.3 s when the hand strikes, so both people are in the picture. | A grab, a slap, a sudden lunge. Rare: once per scene. | 0.6 to 1.2, usually 0.8 | 0:10.8 |
| **He runs into the lens** `run_into_lens` | Camera low and still, the runner comes at us and fills the picture. The only move that gets FASTER until the cut. | A quick proud or silly moment, a lunge at the viewer. | 0.9 to 1.8, usually 1.4 | 0:52.0 |
| **Quick pull back, reveal** `quick_reveal` | Starts on the hand or face, shoots back and slows down when the whole truth is in the picture. | He is stone, everybody is free, all of them are watching. The strongest move of the film: a few times only. | 0.9 to 1.9, usually 1.1 | 0:59.4, 1:42.4, 2:27.4, 2:40.1 |
| **Swing to the clue** `clue_swing` (needs A and B) | Rests on one thing (A), then swings over to the clue or the face (B). Speeds up, the answer comes at the end. | He remembers, he understands, the clue from earlier pays off. | 1.4 to 1.9, usually 1.8 | 1:44.5, 1:58.2, 2:00.1 |

### The prop

| Move | What the camera does | Use it for | Seconds | Seen at |
|---|---|---|---|---|
| **Push to the prop** `prop_push` | From below towards the clock (or card, badge, page) until it nearly fills the width. All text readable from the first frame. | The thing the line is about. Repeat the same prop through the film as a countdown. | 0.6 to 1.6, usually 1.2 | 0:16.6, 1:18.0, 1:33.4, 2:13.6, 2:25.1 |

### Rest

| Move | What the camera does | Use it for | Seconds | Seen at |
|---|---|---|---|---|
| **Almost still** `hold` | Two whole bodies, nearly no camera. The action inside the picture does the work (2 to 8% per second, never frozen). | Someone turns to stone, a trick is shown, a quiet look. | 0.8 to 2.3, usually 1.5 | 0:11.5, 0:13.6, 0:41.9, 0:42.9, 1:31.2, 2:02.7, 2:19.3 |

## Where Harish's rules win

- Our creature's head centre stays on the 25% line (y 480 of 1920) in every shot he is in, and he is in the first frame of the film.
- Waist-up is the closest we go, and not more than 1 shot in 8.
- Heads and words are never cut off or hidden. Signs and cards show all text from the first frame.
- The camera never goes through a wall, a prop or a person.
- **This replaces the older "2 to 4 seconds per camera take" rule** from the SensBlox book when we film in the N0vix style.

## How it was measured

- The video was played in a browser and measured 10 times a second with `pipeline/tools/camera_check/track.cjs`; each shot was also looked at by eye. Only numbers and our own words were kept, no pictures.
- Speed is how far the picture slides and tilts. Zoom and roll are listed apart. Shots 1 to 46 (0:00 to 0:56) have height and side listed; from 47 on they are in the picture column. Shots 111 to 114 were judged by eye only, 131 joins five calm shots.
- Fast bodies and blur make some numbers weak (column `weak` in the table).
- Angles and distances in the moves file are our reading by eye, fitted to those numbers.
