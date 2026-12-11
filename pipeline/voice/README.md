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
