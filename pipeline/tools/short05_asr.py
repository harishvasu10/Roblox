import soundfile as sf, numpy as np, json
from faster_whisper import WhisperModel
a, sr = sf.read('/mnt/project-files/short05/voice/short05_voice_v3_scary_takeA.wav', dtype='float32')
if a.ndim > 1: a = a.mean(1)
if sr != 16000:
    import librosa; a = librosa.resample(a, orig_sr=sr, target_sr=16000)
m = WhisperModel('small.en', device='cpu', compute_type='int8')
segs, _ = m.transcribe(a, word_timestamps=True, beam_size=5)
W = [dict(w=w.word.strip(), s=round(w.start, 2), e=round(w.end, 2)) for s in segs for w in s.words]
json.dump(W, open('/tmp/s5w/words.json', 'w'))
print(len(W), W[-1])
