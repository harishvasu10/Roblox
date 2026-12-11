# Free voiceover (commercial use OK)

Kokoro-82M (Apache-2.0) voice `am_adam`, made into the Roblox-kid voice (+4 semitones with formants, pauses cut
to 0.12 s) and fitted onto an existing video's word timings so picture, captions and SFX stay unchanged.

Setup (Python 3.12 venv; spaCy does not build on 3.13):
    uv venv -p 3.12 kvenv && VIRTUAL_ENV=kvenv uv pip install torch --index-url https://download.pytorch.org/whl/cpu
    VIRTUAL_ENV=kvenv uv pip install kokoro soundfile librosa en_core_web_sm@https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl
    apt-get install rubberband-cli

Short #2:
    kvenv/bin/python voice/kokoro_tts.py voice/short02_script.txt /tmp/kv/full am_adam 1.0
    kvenv/bin/python voice/kokoro_tts.py voice/short02_script.txt /tmp/kv/fast am_adam 1.4
    kvenv/bin/python voice/fit_to_words.py web/short02_words.js <old_voice.wav> <out.wav> /tmp/kv/full.wav /tmp/kv/fast.wav
For a NEW Short there is no old voice: generate, then pitch +4 st / tempo 1.2 (ffmpeg rubberband) and time captions from it.

## APPROVED VOICE TEMPLATE (Harish, 2026-12-11) - use for every Short
1. ElevenLabs (paid Creator plan), voice **Adam - Dominant, Firm** (`pNInz6obpgDQGcFmaJgB`), model **eleven_v4**,
   plain script with ONE tag at the very start: `[dramatic, exaggerated]` (no per-line emotion tags).
2. Kid voice = the v4 chain exactly: `ffmpeg -i raw.mp3 -af "rubberband=pitch=1.26:tempo=1.2" -ar 48000 kid.wav`
   (formants shift with the pitch), then cut every pause to ~0.12 s.
3. Re-voicing an existing video: tempo 1.035 instead of 1.2, `asr_words.py`, then `FIT_SEMI=0 fit_to_words.py`.
