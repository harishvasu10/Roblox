# Short 16, "Tilt" (title: Sticky Hands)

A feel-good story: every night at midnight the whole town tips over into a giant mouth, and everything the boy holds comes off. 156 seconds, 4,680 pictures, 30 per second, filmed in Roblox Studio at 2160 x 3840.

| Folder | What is in it |
|---|---|
| `script/` | idea card, final script (v12), storyline, last story score, clip plan, building notes for Studio |
| `code/` | all Studio modules as they were for the finished film (TiltStage = stage and handovers, TiltClipsA/B/C = the clips, TiltGlide = camera of every picture) |
| `rooms/` | Python that builds the rooms, the town, the things and their textures |
| `glides/` | "one place = one camera": bakes smooth camera joints, measures the speed of the camera |
| `preview/` | quick preview and overlap test outside Studio |
| `camera/`, `sky/` | camera measuring tools, sky with clouds (v6) |
| `captions/`, `sfx/` | one-word captions, sound mix script (no sound files) |
| `final4k/` | captions strip for 4K, joining, checks of small copies |
| `studio_pc_programs/` | programs that ran beside Studio: 4K filming, missing pictures, encoding, whole-film checks (`CHANGES.txt` explains them) |

## What we learned

- Same place = one gently moving camera. Cut only when the next thing is far away. Measure the camera speed before filming.
- People must move over a joint as one whole body (`E.handover` in TiltStage), or arms and legs come apart.
- Scan the finished 4K for brightness jumps between two neighbouring pictures. Studio sometimes changes the light of the whole picture, above all just after a camera jump: give short retakes a run-up of 12 pictures.
- Choose houses by name, never by their order in the folder: the order changes and things flash for one picture.
- Upload format: H.264 High, 2 B-frames, closed GOP 15, about 50 Mbit/s, AAC 48 kHz, fast start.

Not in here, because this repo is public: voice, music, sound files, bought or catalog meshes, pictures and the film.
