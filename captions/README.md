# Captions (Gneef style, made with Remotion)

One word at a time in Tahoma Bold, timed to the voice. Style: `GNEEF_CAPTION_STYLE.md`. The agent that runs all this: `.claude/agents/caption-maker.md`.

**1. Time the words** (Claude's cloud machine; needs Python with `torch torchaudio num2words`, and ffmpeg)

    python tools/align_words.py --script examples/bubble_boy_script.txt --cast examples/bubble_boy_cast.json --audio voice.mp3 --out captions.json

`cast.json` holds the names that keep a capital, who says each quote (in order), and each speaker's colour. `--speed 1.35 --semitones 3` are the defaults because that is our locked voice.

**2. Render** (Windows, so the real Tahoma Bold is used; needs Node 20+)

    npm install
    node render.mjs --captions captions.json --out captions.mov --frames 4073
    node render.mjs --captions captions.json --video film.mp4 --frames 4073 --out film_captioned.mp4

The first makes a see-through overlay (ProRes 4444). The second burns the captions onto the film and keeps its sound. Add `--scale 2` for 4K, `--concurrency 2` when the PC is busy, `--still 45 --out test.png` for a quick look. Remotion downloads its own small browser the first time.

The last line printed must say `font: Tahoma Bold`. On a computer without it, a free look-alike with the same letter spacing is used (`public/GneefFallback-Bold.ttf`, made from DejaVu Sans Condensed Bold by `tools/make_fallback_font.py`).
