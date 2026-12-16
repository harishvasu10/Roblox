# Short #5 render/review/finish scripts (copied from /tmp working dirs)
Paths inside assume the working dirs used on 2026-12-15: /tmp/rv (frames, clips), /tmp/a5 (SFX mix), /tmp/cm (music). Adjust the top lines before reuse.
- run.sh / q.sh: render clips with 3 workers sharing a queue (mkdir lock per clip) via render/clip05.mjs. rebal.sh rebalances; redo.sh N.. re-renders single clips.
- reel.sh / reel_full.sh: numbered review reel (clip labels + frame numbers + overall timecode).
- flick.py: per-clip flicker scan (peaks should stay under ~7 %, only on whips/blinks).
- strip.py / sheet.py: still strips and our-vs-SensBlox side-by-side sheets.
Finish chain: frames -> lanczos 1080x1920 crf 15 + voice -> Remotion captions (Short05Captions, y 0.545) overlay ->
tools/make_short05_audio.py VOICE OUT (SFX + beds, ducked, -14 LUFS) -> tools/music/capmix.py MUSIC NAME UNDER CAP (music UNDER dB under voice,
capped CAP dB under while he speaks; Harish's pick: 12 / 9) -> mux (-c:v copy, AAC 320k) -> zip -0 + split 24m + join .bat -> PC -> join on PC
(Remote Control) and name the file by the title.
