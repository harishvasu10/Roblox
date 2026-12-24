"""Mr. Lullaby's music box: seven notes, number six is a dead tooth (only a click). Own tune, made by code.
Usage: python music_box.py OUT_FOLDER"""
import sys, numpy as np, soundfile as sf
SR = 48000
NOTES = [76, 72, 69, 71, 68, None, 69]          # A minor, own tune
def tooth(m, detune=0.0, dur=2.2):
    t = np.arange(int(SR * dur)) / SR; f = 440 * 2 ** ((m - 69 + detune) / 12)
    parts = [(1, 1, 1.5), (2.76, .35, 5), (5.4, .16, 11), (8.93, .06, 20)]
    x = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-d * t) for r, a, d in parts)
    x[:96] *= np.linspace(0, 1, 96)
    return .3 * x
def click():
    t = np.arange(int(SR * .05)) / SR
    return .12 * np.random.default_rng(3).normal(size=len(t)) * np.exp(-160 * t)
def phrase(gap, pitch=0.0, slow=0.0):
    out = np.zeros(int(SR * (sum(gap * (1 + slow * i) for i in range(7)) + 3))); p = 0
    for i, n in enumerate(NOTES):
        s = click() if n is None else tooth(n, pitch - .12 * (i % 2))
        out[p:p + len(s)] += s; p += int(SR * gap * (1 + slow * i))
    return out
o = sys.argv[1] + '/'
sf.write(o + 'box_tune_fast.wav', phrase(.28), SR)
sf.write(o + 'box_tune_slow.wav', phrase(.5), SR)
sf.write(o + 'box_tune_dying.wav', phrase(.45, -3, .35), SR)
for i, n in enumerate(NOTES):
    sf.write(o + f'box_note_{i+1}.wav', click() if n is None else tooth(n), SR)
b = np.zeros(SR * 4)
for k in range(8):
    c = click() * (2 if k % 2 else 1.4); b[k * SR // 2:k * SR // 2 + len(c)] += c
sf.write(o + 'ticking_loop_4s.wav', b, SR)
