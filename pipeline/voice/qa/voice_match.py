"""Compare candidate voices with a reference voice: median pitch (f0), pitch spread, brightness (spectral centroid)
and timbre distance (MFCC). Used to match the approved kid voice (body f0 ~154 Hz).
Usage: python voice/qa/voice_match.py <reference.wav> <candidate.wav> [...]
"""
import sys
import librosa, numpy as np
def feats(f):
    y, sr = librosa.load(f, sr=24000)
    f0, _, _ = librosa.pyin(y[:sr * 60], fmin=80, fmax=700, sr=sr)
    m = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=20)[1:]
    return np.nanmedian(f0), np.nanstd(f0), m.mean(1), np.median(librosa.feature.spectral_centroid(y=y, sr=sr))
r = feats(sys.argv[1]); print('reference  f0 %.0f sd %.0f cent %.0f' % (r[0], r[1], r[3]))
for f in sys.argv[2:]:
    k = feats(f); print('%-40s f0 %.0f sd %.0f cent %.0f mfccdist %.1f' % (f.split('/')[-1], k[0], k[1], k[3], np.linalg.norm(k[2] - r[2])))
