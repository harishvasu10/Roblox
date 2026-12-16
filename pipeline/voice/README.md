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

## APPROVED VOICE TEMPLATE = "voice V7" (Harish, 2026-12-11) - use for every Short
1. ElevenLabs (paid Creator plan), voice **Adam - Dominant, Firm** (`pNInz6obpgDQGcFmaJgB`), model **eleven_v4**,
   plain script, **no audio tags** (a `[dramatic, exaggerated]` tag makes the hook shout an octave high).
2. Cut every pause to ~0.12 s.
3. ONE continuous rubberband R3 pass on the whole take (never per phrase, that warbles/"shatters"):
       rubberband -3 -p 4 -T 1.03 raw.wav kid.wav        # +4 semitones (x1.26), formants shift -> kid voice
       rubberband -3 -F -p -2 kid.wav kid_final.wav       # pitch back down 2 semitones, kid formants kept (~154 Hz)
4. Re-voicing an existing video: `asr_words.py` then `place_phrases.py <words.js> <old.wav> <take.wav> <out.wav> 4 -2`.
   Final approved Short #2 voice = "voice A fixed" (`voiceover_adam_robloxkid_v9A_paid_fixed.wav`): same chain, chunk tails
   cut at the gap midpoint so no sound plays twice (no stutters). QA: `qa/asr.py` -> `qa/compare_words.py`, `qa/voice_match.py`.
5. Mix: VOICE_DB -16.2 (make_short02_audio.py), master -14 LUFS / -1.5 dBTP.
