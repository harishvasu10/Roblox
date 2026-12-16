"""Word times for a TTS take that has no timestamps (e.g. ElevenLabs): faster-whisper word timestamps, matched to the
caption words (web/short*_words.js) so fit_to_words.py can use it.  Usage: asr_words.py <take.wav> <words.js>
Writes <take>.words.json and prints any words the recognizer heard differently."""
import json, re, sys, difflib
import librosa
from faster_whisper import WhisperModel
wav, wjs = sys.argv[1:3]
s = open(wjs).read(); s = s[s.index('['): s.rindex(']') + 1].replace('null', 'None'); OW = eval(s)
y, _ = librosa.load(wav, sr=16000)
segs, _ = WhisperModel('small.en', device='cpu', compute_type='int8').transcribe(y, word_timestamps=True, language='en', beam_size=1)
A = [(w.word.strip(), w.start, w.end) for sg in segs for w in sg.words]
n = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
o, a = [n(w[1]) for w in OW], [n(w[0]) for w in A]
st, en = [None] * len(OW), [None] * len(OW)
diffs = []
for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, o, a, autojunk=False).get_opcodes():
    if t != 'equal': diffs.append((o[i1:i2], a[j1:j2], round(OW[i1][0], 1) if i1 < len(OW) else None))
    if t == 'equal':
        for k in range(i2 - i1): st[i1 + k], en[i1 + k] = A[j1 + k][1], A[j1 + k][2]
    elif t == 'replace':                       # e.g. 11:59 -> "11 59": spread over the caption words
        t0, t1, m = A[j1][1], A[j2 - 1][2], i2 - i1
        for k in range(m): st[i1 + k], en[i1 + k] = t0 + (t1 - t0) * k / m, t0 + (t1 - t0) * (k + 1) / m
known = [i for i in range(len(OW)) if st[i] is not None]
for i in range(len(OW)):
    if st[i] is None:                          # missed by the recognizer: between its neighbours
        p = max([j for j in known if j < i], default=None); q = min([j for j in known if j > i], default=None)
        st[i] = en[p] if p is not None else 0.0; en[i] = st[q] if q is not None else st[i] + 0.2
json.dump([[OW[i][1], float(st[i]), float(en[i])] for i in range(len(OW))], open(wav[:-4] + '.words.json', 'w'))
print('heard differently:', diffs)
