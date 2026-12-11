"""Fit a new voiceover onto the old one's word timings, so picture, captions and SFX stay exactly as they are.

The old voice is split into phrases at its pauses; each phrase of the new TTS is stretched on its own (rubberband R3,
--timemap anchors at every word start = caption time) and placed at the old phrase's time, with silence between.
It is pitched up +4 semitones with the formants (the approved "Roblox kid" chain used on the Adam voice).
Several TTS takes at different speeds can be given: each phrase uses the take that needs the least stretching.
New-voice pauses are first cut to 0.12 s, like the approved voice.

Usage: fit_to_words.py <words.js> <old_voice.wav> <out.wav> <raw1.wav> [<raw2.wav> ...]   (raw*.words.json beside them)
"""
import json, re, subprocess, sys
import numpy as np, soundfile as sf

wjs, oldv, out, *raws = sys.argv[1:]
SEMI = float(__import__("os").environ.get("FIT_SEMI", "4.0"))
import os
DEBUG = [float(v) for v in os.environ.get('FITDBG', '').split(',') if v]
s = open(wjs).read(); s = s[s.index('['): s.rindex(']') + 1].replace('null', 'None'); OW = eval(s)
norm = lambda w: re.sub(r"[^a-z0-9':]", '', w.lower())

def load_take(path):
    x, sr = sf.read(path)
    NW = json.load(open(path[:-4] + '.words.json'))
    assert len(NW) == len(OW) and all(norm(a[0]) == norm(b[1]) for a, b in zip(NW, OW)), 'words differ from captions'
    env = lambda y: np.array([np.sqrt(np.mean(y[i:i + 120] ** 2)) for i in range(0, len(y) - 120, 120)])  # 5 ms at 24k
    db = 20 * np.log10(env(x) + 1e-9); top = db.max(); v = db > top - 40
    keep = np.ones(len(x), bool); i = 0
    while i < len(v):                                   # cut every pause to 0.12 s
        if not v[i]:
            j = i
            while j < len(v) and not v[j]: j += 1
            if (j - i) * 0.005 > 0.12: keep[int((i * 0.005 + 0.06) * sr): int((j * 0.005 - 0.06) * sr)] = False
            i = j
        else: i += 1
    cum = np.cumsum(keep) / sr
    rm = lambda t: float(cum[min(int(t * sr), len(cum) - 1)])
    x = x[keep]
    NW = [[w, rm(a), rm(b)] for w, a, b in NW]
    vo = 20 * np.log10(env(x) + 1e-9) > top - 40
    def speech_end(a, b):                               # token end times include trailing silence
        i0, i1 = int(a / 0.005), min(int(b / 0.005), len(vo) - 1)
        w = np.where(vo[i0:i1 + 1])[0]
        return (i0 + w[-1] + 1) * 0.005 if len(w) else b
    def onset(t):                                       # walk back to where the sound really starts (word times are late)
        i = int(t / 0.005); k = 0
        while i - k - 1 >= 0 and vo[i - k - 1] and k < 30: k += 1
        return max(0.0, t - k * 0.005 - 0.015)
    speech_end.onset = onset
    return x, sr, NW, speech_end

TAKES = [load_take(p) for p in raws]
SR = TAKES[0][1]

o, osr = sf.read(oldv)
if o.ndim > 1: o = o.mean(1)
OLD_END = len(o) / osr
env = np.array([np.sqrt(np.mean(o[i:i + int(osr * 0.005)] ** 2)) for i in range(0, len(o), int(osr * 0.005))])
db = 20 * np.log10(env + 1e-9); voiced = db > db.max() - 38
def old_end(a, b):
    """end of speech of the word starting at a, when the next starts at b: the start of a >=50 ms silence in [a, b]"""
    run = 0
    for k in range(int(a / 0.005) + 6, int(b / 0.005)):
        run = run + 1 if not voiced[min(k, len(voiced) - 1)] else 0
        if run >= 10: return (k - run + 1) * 0.005
    return None
last = max(np.where(voiced)[0]) * 0.005 + 0.03
ends = [old_end(OW[k][0], OW[k + 1][0]) for k in range(len(OW) - 1)] + [last]
phr, cur = [], []
for k in range(len(OW)):
    cur.append(k)
    if ends[k] is not None: phr.append(cur); cur = []
if cur: phr.append(cur)

outbuf = np.zeros(int(OLD_END * SR) + SR)
log = []
for ph in phr:
    k0, k1 = ph[0], ph[-1]
    o0, o1 = OW[k0][0], ends[k1]
    nxt = OW[k1 + 1][0] if k1 + 1 < len(OW) else OLD_END
    best = None
    for ti, (x, _, NW, speech_end) in enumerate(TAKES):
        n0 = NW[k0][1]; n1 = speech_end(NW[k1][1], NW[k1][2] + 0.15) + 0.05
        if k1 + 1 < len(NW): n1 = min(n1, NW[k1 + 1][1] + 0.01)    # never run into the next word (no doubled sounds)
        # never squeeze harder than 0.62x: a phrase may run on into the old pause (up to 40 ms before the next phrase)
        dur = max(0.05, o1 - o0, min(nxt - 0.04 - o0, (n1 - n0) * 0.62))
        cost = abs(np.log(dur / (n1 - n0)))
        if best is None or cost < best[0] - 0.05: best = (cost, ti, n0, n1, dur)
    _, ti, n0, n1, dur = best
    x, _, NW, se = TAKES[ti]
    # lead-in: start at the real onset of the first sound, placed that much before the caption time
    prev_end = log[-1][4] if log else 0.0
    lead = min(n0 - se.onset(n0), max(0.0, o0 - prev_end - 0.02))
    if k0 > 0: lead = min(lead, max(0.0, n0 - NW[k0 - 1][2]) + 0.02)   # nor back into the previous word
    seg = x[int((n0 - lead) * SR): int(n1 * SR)].copy()
    f = int(0.012 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    sf.write('/tmp/fit_in.wav', seg, SR)
    with open('/tmp/fit_map.txt', 'w') as fm:
        L = int(lead * SR)
        fm.write('0 0\n'); prev = (L, L)
        if L > 120: fm.write(f'{L} {L}\n')
        for k in ph[1:]:
            # word start -> its caption time, but never more than 90 ms off an even stretch of the phrase
            # (forcing every word exactly made single words 3x fast/slow and smeared them)
            a0 = int((NW[k][1] - n0) * SR); uni = a0 * dur / (n1 - n0)
            a_ = L + a0; b_ = L + int(uni + np.clip((OW[k][0] - o0) * SR - uni, -0.09 * SR, 0.09 * SR))
            if a_ > prev[0] + 120 and b_ > prev[1] + 120 and b_ < dur * SR - 120: fm.write(f'{a_} {b_}\n'); prev = (a_, b_)
    subprocess.run(['rubberband', '-3', '-q', '-p', str(SEMI), '-M', '/tmp/fit_map.txt', '-D', f'{dur + lead:.4f}', '/tmp/fit_in.wav', '/tmp/fit_out.wav'],
                   check=True, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    y, _ = sf.read('/tmp/fit_out.wav')
    i = int((o0 - lead) * SR); outbuf[i: i + len(y)] += y[: len(outbuf) - i]
    log.append((dur / (n1 - n0), ti, o0, ' '.join(OW[k][1] for k in ph), o0 + dur))
    if DEBUG and any(abs(o0 - t) < 1.5 for t in DEBUG):
        alts = []
        for tj, (xx, _, NWj, se) in enumerate(TAKES):
            a0 = NWj[k0][1]; a1 = se(NWj[k1][1], NWj[k1][2] + 0.1) + 0.03
            alts.append('take%d raw %.2f' % (tj, a1 - a0))
        print('DBG @%.2f old %.2f (avail %.2f) chose take%d dur %.2f | %s | %s' % (o0, o1 - o0, nxt - 0.04 - o0, ti, dur, ', '.join(alts), log[-1][3]))
outbuf = outbuf[: int(OLD_END * SR)]
r = np.array([q[0] for q in log])
print(len(phr), 'phrases; takes used', np.bincount([q[1] for q in log], minlength=len(TAKES)).tolist(),
      '; stretch min %.2f median %.2f max %.2f' % (r.min(), np.median(r), r.max()))
for q in sorted(log)[:4] + sorted(log)[-3:]: print('  %.2f take%d @%.2f  %s' % q[:4])
sf.write('/tmp/fit_full.wav', outbuf / (np.abs(outbuf).max() + 1e-9) * 0.9, SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/fit_full.wav', '-ar', '48000', '-ac', '1', out], check=True)
print('wrote', out)
