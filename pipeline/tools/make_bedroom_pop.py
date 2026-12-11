"""Original upbeat lo-fi bedroom-pop instrumental, made entirely in code (no samples, no copied melody).
Style reference only (Harish asked for "something like Numbers"): drum machine, warm bass, chorused clean
guitar arpeggios (Karplus-Strong), a cute synth lead, soft pad, tape wobble + light hiss. Everything here is
original, so it is 100 % ours and safe for a monetized channel.

Usage: python3 tools/make_bedroom_pop.py <out_dir> [seed]
Writes <out_dir>/bedroom_pop.wav (48 kHz stereo, -14 LUFS after ffmpeg) and a 0-dB-safe raw mix.
"""
import sys, os
import numpy as np
from scipy.signal import butter, sosfilt, lfilter
from scipy.io import wavfile

SR = 48000
BPM = 124.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 7)


def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
def t_(n): return np.arange(n) / SR


def adsr(n, a=0.005, d=0.1, s=0.6, r=0.05):
    e = np.ones(n) * s
    na, nd, nr = int(a * SR), int(d * SR), int(r * SR)
    na = min(na, n); e[:na] = np.linspace(0, 1, na)
    nd = min(nd, n - na); e[na:na + nd] = np.linspace(1, s, nd)
    nr = min(nr, n); e[n - nr:] *= np.linspace(1, 0, nr)
    return e


# ---------- instruments ----------
def kick():
    n = int(0.35 * SR); t = t_(n)
    f = 45 + 90 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 1.0


def snare():
    n = int(0.25 * SR); t = t_(n)
    noise = hp(rng.standard_normal(n), 1500) * np.exp(-t * 18)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25)
    return 0.55 * noise + 0.5 * tone


def hat(open_=False):
    n = int((0.22 if open_ else 0.05) * SR); t = t_(n)
    return hp(rng.standard_normal(n), 7000, 4) * np.exp(-t * (12 if open_ else 70)) * 0.25


def bass(m, dur):
    n = int(dur * SR); t = t_(n); f = mtof(m)
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) + 0.12 * np.sign(np.sin(2 * np.pi * f * t))
    return lp(x, 900) * adsr(n, 0.004, 0.15, 0.7, 0.04) * 0.55


def pluck(m, dur, bright=0.5):
    """Karplus-Strong guitar pluck via a comb lfilter."""
    n = int(dur * SR); f = mtof(m); N = max(2, int(round(SR / f)))
    burst = np.zeros(n); k = min(N, n)
    burst[:k] = lp(rng.uniform(-1, 1, k), 2500 + 4000 * bright)
    d = 0.996
    a = np.zeros(N + 2); a[0] = 1; a[N] = -d / 2; a[N + 1] = -d / 2
    y = lfilter([1.0], a, burst)
    return y * adsr(n, 0.001, 0.05, 1.0, 0.03) * 0.5


def lead(m, dur):
    n = int(dur * SR); t = t_(n); f = mtof(m)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * t) * np.clip(t / 0.15, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    x = 0.6 * np.sin(ph) + 0.25 * np.sign(np.sin(ph)) * 0.5 + 0.15 * np.sin(2 * ph)   # soft square-ish
    return lp(x, 3200) * adsr(n, 0.01, 0.12, 0.65, 0.06) * 0.32


def pad(ms, dur):
    n = int(dur * SR); t = t_(n); x = np.zeros(n)
    for m in ms:
        for det in (-0.06, 0.06):
            f = mtof(m + det); x += (2 * ((t * f) % 1) - 1)
    return lp(x / (2 * len(ms)), 1400) * adsr(n, 0.4, 0.3, 0.8, 0.5) * 0.18


# ---------- song ----------
# Original progression in D major, 2 bars each half: Dmaj7 | Bm9 | Gmaj7 | A6sus -> A
CHORDS = [  # (root midi for bass, chord tones midi for guitar/pad)
    (38, [62, 66, 69, 73]),   # Dmaj7
    (35, [59, 62, 66, 73]),   # Bm9-ish
    (43, [59, 62, 67, 71]),   # Gmaj7
    (45, [61, 64, 69, 71]),   # A6
]
# Original lead motif (scale degrees in D major pentatonic), 2 bars, plus an answer phrase
PENT = [62, 64, 66, 69, 71, 74, 76, 78]
MOTIF_A = [(0, 4, 0.5), (0.5, 5, 0.5), (1, 6, 1.0), (2.5, 5, 0.5), (3, 4, 0.5), (3.5, 3, 0.5), (4, 4, 1.5), (6, 2, 0.5), (6.5, 3, 1.0)]
MOTIF_B = [(0, 3, 0.5), (0.5, 4, 0.5), (1, 5, 0.75), (2, 4, 0.5), (2.5, 3, 0.5), (3, 2, 1.0), (4.5, 1, 0.5), (5, 2, 0.5), (5.5, 3, 1.5)]

SECTIONS = [  # (name, bars, layers)
    ('intro', 4, {'gtr'}),
    ('verse', 8, {'gtr', 'drums', 'bass'}),
    ('pre', 4, {'gtr', 'drums_half', 'bass', 'pad'}),
    ('chorus', 8, {'gtr', 'drums', 'bass', 'pad', 'lead'}),
    ('verse', 8, {'gtr', 'drums', 'bass', 'lead_soft'}),
    ('chorus', 8, {'gtr', 'drums', 'bass', 'pad', 'lead'}),
    ('break', 4, {'gtr', 'pad'}),
    ('chorus', 8, {'gtr', 'drums', 'bass', 'pad', 'lead'}),
    ('verse', 8, {'gtr', 'drums', 'bass'}),
    ('chorus', 8, {'gtr', 'drums', 'bass', 'pad', 'lead'}),
    ('outro', 4, {'gtr', 'pad'}),
]


def place(bus, x, t, gain=1.0):
    i = int(t * SR)
    if i >= len(bus): return
    m = min(len(x), len(bus) - i)
    bus[i:i + m] += x[:m] * gain


def build():
    total_bars = sum(b for _, b, _ in SECTIONS)
    N = int((total_bars * BAR + 3.0) * SR)
    drums, bas, gtr_l, gtr_r, pads, leads = (np.zeros(N) for _ in range(6))
    K, S = kick(), snare()
    bar0 = 0
    for name, bars, lay in SECTIONS:
        for b in range(bars):
            gb = bar0 + b; t0 = gb * BAR
            root, tones = CHORDS[(gb // 2) % 4] if name != 'intro' else CHORDS[(b // 1) % 4]
            # guitar: 8th-note arpeggio, chorused across L/R
            pat = [0, 2, 1, 3, 2, 1, 3, 2] if b % 2 == 0 else [0, 1, 2, 3, 2, 3, 1, 2]
            for k, p in enumerate(pat):
                m = tones[p] + (12 if (k == 7 and b % 4 == 3) else 0)
                pl = pluck(m, BEAT * 1.6, bright=0.4 + 0.1 * (k % 2))
                vel = 0.9 if k % 2 == 0 else 0.7
                place(gtr_l, pl, t0 + k * BEAT / 2 + 0.004 * rng.random(), vel)
                place(gtr_r, pl, t0 + k * BEAT / 2 + 0.012 + 0.004 * rng.random(), vel * 0.85)
            if 'bass' in lay:
                rhythm = [(0, 1.5), (1.5, 0.5), (2, 1.0), (3, 0.5), (3.5, 0.5)]
                for j, (bt, d) in enumerate(rhythm):
                    m = root + (12 if j == 3 else 0) + (7 if j == 4 else 0)
                    place(bas, bass(m, d * BEAT * 0.95), t0 + bt * BEAT)
            if 'drums' in lay or 'drums_half' in lay:
                half = 'drums_half' in lay
                for beat in range(4):
                    tb = t0 + beat * BEAT
                    if beat in (0, 2) or (not half and beat == 2.5): place(drums, K, tb, 1.0)
                    if not half and beat == 1 and b % 2 == 1: place(drums, K, tb + BEAT / 2, 0.7)
                    if beat in (1, 3): place(drums, S, tb, 0.8 if not half else 0.5)
                    for e in (0, 0.5):
                        swing = 0.02 * BEAT if e else 0
                        place(drums, hat(open_=(beat == 3 and e == 0.5 and b % 4 == 3)), tb + e * BEAT + swing,
                              0.9 if e == 0 else 0.6)
                if b == bars - 1 and not half:   # little fill into the next section
                    for e in (2.5, 3.0, 3.25, 3.5, 3.75):
                        place(drums, S, t0 + e * BEAT, 0.45 + 0.1 * e / 3.75)
            if 'pad' in lay and b % 2 == 0:
                place(pads, pad(tones, 2 * BAR), t0)
            if ('lead' in lay or 'lead_soft' in lay) and b % 2 == 0:
                motif = MOTIF_A if (b // 2) % 2 == 0 else MOTIF_B
                if 'lead_soft' in lay and (b // 2) % 2 == 1: motif = []
                g = 1.0 if 'lead' in lay else 0.55
                for bt, deg, d in motif:
                    m = PENT[deg] + (12 if name == 'chorus' and bar0 > 40 and deg < 3 else 0)
                    place(leads, lead(m, d * BEAT * 0.95), t0 + bt * BEAT, g)
        bar0 += bars
    end = total_bars * BAR
    # mix
    drums = lp(drums, 9000); drums = np.tanh(drums * 1.4) / 1.4
    duck = np.ones(N)                                     # gentle sidechain pump from the kick
    for i in range(int(end / BEAT)):
        s = int(i * BEAT * SR); m = min(int(0.18 * SR), N - s)
        duck[s:s + m] = np.minimum(duck[s:s + m], 1 - 0.3 * np.exp(-np.arange(m) / (0.05 * SR)))
    L = 0.9 * drums + 0.8 * bas + 0.8 * gtr_l * duck + 0.7 * pads * duck + 0.75 * leads * duck
    R = 0.9 * drums + 0.8 * bas + 0.8 * gtr_r * duck + 0.7 * pads * duck + 0.75 * leads * duck
    st = np.stack([L, R])
    # lo-fi: tape wobble (slow pitch drift), warmth, light hiss
    tt = t_(N)
    wob = 0.0018 * np.sin(2 * np.pi * 0.35 * tt) + 0.0007 * np.sin(2 * np.pi * 4.1 * tt)
    idx = np.clip(np.arange(N) + wob * SR, 0, N - 1)
    st = np.stack([np.interp(idx, np.arange(N), ch) for ch in st])
    st = np.stack([lp(ch, 11000) for ch in st])
    st = np.tanh(st * 1.2) / 1.2
    st += 0.004 * np.stack([lp(rng.standard_normal(N), 6000) for _ in range(2)])
    # fades and trim
    n_end = int((end + 1.5) * SR); st = st[:, :n_end]
    st[:, :int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))
    st[:, -int(2.0 * SR):] *= np.linspace(1, 0, int(2.0 * SR))
    return st / (np.max(np.abs(st)) + 1e-9) * 0.9


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    st = build()
    wavfile.write(f'{out}/bedroom_pop_raw.wav', SR, (st.T * 32767).astype(np.int16))
    print('length %.1f s' % (st.shape[1] / SR), '| wrote', out)
