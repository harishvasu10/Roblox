# Captions for Bubble Boy: how to render on the PC

Word times: `/mnt/project-files/short07/captions/bubble_boy_captions.json` (567 words, made from the full 1.35x voice).

In a copy of this folder on the PC (Node 22 is fine), with the JSON next to it:

    npm install
    node render.mjs --captions bubble_boy_captions.json --still 45 --out test.png
    node render.mjs --captions bubble_boy_captions.json --out captions.mov --frames 4073
    node render.mjs --captions bubble_boy_captions.json --video film.mp4 --frames 4073 --out final.mp4

Line 2 is a quick test. Line 3 makes the see-through overlay (ProRes 4444). Line 4 burns the captions onto the film instead. Use line 3 or line 4, not both. `--scale 2` gives 4K, `--concurrency 2` is gentler while the PC is busy.

- The last printed line must say `font: Tahoma Bold`. The kit has not been run on Windows yet, so do the test image first.
- The film must be 30 fps and start on the first frame of the voice.
- Position: Gneef's captions sit 68% down, not at y 0.545. Keep faces and signs out of the centre between y 1255 and 1370. `--y` moves all captions (default 1335).
- Remotion downloads its own small browser on the first run.
- If the voice file changes, the word times must be made again.
