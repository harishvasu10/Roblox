"""Word timestamps of a voice file with faster-whisper small.en (run in the kvenv).
Usage: kvenv/bin/python voice/qa/asr.py <voice.wav> <out.json>
"""
import sys, json, re
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8')
import soundfile as sf, librosa
y, _ = librosa.load(sys.argv[1], sr=16000)
segs, _ = m.transcribe(y, word_timestamps=True, language='en', beam_size=1)
W = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
json.dump(W, open(sys.argv[2], 'w')); print(len(W), 'words')
