# The first 4 seconds (clips 1 to 5, frames 0 to 154): the most important shot of the film

Harish on the last film: "need some wide first frame", "the camera movements aren't smooth", "the first frames are feeling too slow". He liked best the opening where the monster really DID something (threw the girl up and ate her). So: wide, fast, smooth, and a strong action.

**Frame 0 (also the cover picture):** the whole dark class. 23 heads down with thumbs up between gold stripes. Grimthumb whole, 3 H high, leaning over them, all six green eyes open, mouth open with pencil teeth. One giant arm is raised high, the huge purple thumb already on its way down. Our boy (teal jacket, gold streaks in his hair) in the brightest gold stripe, ONE eye wide open, scared. Everything readable without sound in half a second.

**Camera:** `opening_path.json`, formula in `tools/opening_sim.py` (`cam(frame)`). One curve from the door side to the front, down and in. Moving at full speed on picture 0, soft slowdown from 0.7 s to 1.5 s, then a slow creep. No snap, no spin, no shake, one direction.

**Action, by picture:**
- 0 to 12: the arm swings down across the whole picture, from top right over the heads to our boy. This big fast hand + the camera together give the speed: 110 to 140 % of the picture width a second, measured in the finished file. The camera alone gives about 60.
- 12 to 16: the thumb brakes ONE hand above our boy's small thumb. Wind: his hair and three sheets of paper fly up. He jerks, his eye gets even bigger.
- 16 to 43 ("a monster plays"): the thumb hovers and trembles a little, six eyes come down close behind it.
- 43 to 67 ("Heads Up, Seven Up"): like a counting rhyme it hops: Jake (left), Lily (right), our boy. One hop on "Heads", one on "Seven", one on "Up".
- 67 to 91 ("with our class"): a quick swing to Lily, right beside him, all eyes look at her thumb.
- 91 to 119 ("If it presses your thumb"): the purple thumb sinks on Lily's thumb. Her thumb really bends down, the desk creaks. Our boy watches with one eye.
- 119 ("you're gone by Monday"): HARD CUT, same angle, bright peach morning, her chair empty. Her pencil rolls and falls off the desk.

**Checks before anything else is filmed:** 1) frame 0 as a still next to `grimthumb_hunting_A.png`; 2) film frames 0 to 154, measure speed and smoothness (tools\camera_smooth_measure.py + report), fix, film again until: 110 to 140 %/s in the first second, no change over 15 % from picture to picture, monster's top never above 25 %, our boy found at once. 3) Time this clip at 1080x1920, at 1800x3200 and at 2160x3840 (10 pictures each) and write the seconds per picture and free memory into PROGRESS.md.
