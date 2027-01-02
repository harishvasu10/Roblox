# SensBlox: which emotion gets which camera move (final, 27 December 2026)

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

### How to use it in a plan

Add the feeling to every take: `{ "clips": [2, 3], "emotion": "face_off", "move": "wide_drift", "A": "hero and dealer", "why": "..." }`
`plan.mjs` stops on a take without a feeling and flags a move that does not fit it. Keep an odd one only with a reason in `"emotionWhy"`.
`check.mjs video.mp4 --plan <slug>_camera_frames.json` flags a camera that is much too fast or too slow for the feeling.
