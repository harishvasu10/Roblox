"""Free voiceover (Kokoro-82M, Apache-2.0, commercial use OK): one sentence at a time, voice am_adam.
Writes <out>.wav (24 kHz mono raw TTS) and <out>.words.json (word, start, end in seconds).
Usage: kokoro_tts.py <script.txt> <out_prefix> [voice=am_adam] [speed=1.0]"""
import json, re, sys
import numpy as np, soundfile as sf
from kokoro import KPipeline

script, out = sys.argv[1], sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else 'am_adam'
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
p = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M')
text = open(script).read()
sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text.replace('\n', ' ')) if s.strip()]
SR = 24000
audio, words, t0 = [], [], 0.0
for s in sents:
    for r in p(s, voice=voice, speed=speed):
        a = r.audio.numpy()
        for tk in r.tokens:
            if tk.start_ts is not None and re.search(r'[A-Za-z0-9]', tk.text):
                words.append([tk.text, t0 + tk.start_ts, t0 + tk.end_ts])
        audio.append(a); t0 += len(a) / SR
sf.write(out + '.wav', np.concatenate(audio), SR)
json.dump(words, open(out + '.words.json', 'w'))
print(len(sents), 'sentences', len(words), 'words', round(t0, 2), 's')
