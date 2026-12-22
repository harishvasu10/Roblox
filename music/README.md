# Background music

- `MUSIC_BOOK.md`: rules, measured numbers, allowed sources.
- `tools/score.py`: lays music under a voice from a cue sheet and writes a report. Run it with `--help` for the cue sheet format.
- `tools/make_loop.py`: turns a short piece into a 3 minute file that repeats without a bump. Use it when Harish wants separate music files.
- `examples/bubble_boy_cues.json`: the plan for Short #7.
- The agent is `.claude/agents/music-director.md`.

Needs ffmpeg, plus `pip install numpy scipy soundfile pyloudnorm`.

Music and voice files stay in the private project folder, never here.
