"""Cleaner re-voicing (Harish: "the voiceover is a little bit shattering"): the WHOLE take is pitched/sped in ONE
continuous rubberband R3 pass (no per-phrase processing = no warble/crackle), then each phrase of the old voice is
cut from it at real silences and placed at its caption time. Only a phrase that would run into the next one is
time-squeezed on its own, and only as much as needed.
Usage: place_phrases.py <words.js> <old_voice.wav> <take.wav> <out.wav> [semitones=4]  (take.words.json beside it)"""
import json, subprocess, sys
import numpy as np, soundfile as sf

wjs, oldv, take, out = sys.argv[1:5]
SEMI = float(sys.argv[5]) if len(sys.argv) > 5 else 4.0
# optional pitch correction that keeps the (kid) formants: e.g. -2 = pitch back down 2 semitones after the +4 kid shift,
# for takes read higher than the reference voice
PCORR = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
s = open(wjs).read(); s = s[s.index('['): s.rindex(']') + 1].replace('null', 'None'); OW = eval(s)
x, SR = sf.read(take)
NW = json.load(open(take[:-4] + '.words.json'))

# old voice phrases (split at its pauses)
o, osr = sf.read(oldv)
OLD_END = len(o) / osr
hop = int(osr * 0.005)
env = np.array([np.sqrt(np.mean(o[i:i + hop] ** 2)) for i in range(0, len(o), hop)])
db = 20 * np.log10(env + 1e-9); voiced = db > db.max() - 38
def old_end(a, b):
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

# new take: voiced map, phrase spans at real sound edges
xe = np.array([np.sqrt(np.mean(x[i:i + int(SR * 0.005)] ** 2)) for i in range(0, len(x), int(SR * 0.005))])
xdb = 20 * np.log10(xe + 1e-9); xv = xdb > xdb.max() - 40; xt = xdb > xdb.max() - 50   # xt: quiet tails ("s")
def onset(t, floor):
    i = int(t / 0.005)
    while i > 0 and xv[i - 1] and (i - 1) * 0.005 > floor: i -= 1
    return max(floor, i * 0.005 - 0.015)
def offset(t, ceil):
    i = min(int(t / 0.005), len(xv) - 1)
    while i < len(xt) - 1 and xt[i + 1] and (i + 1) * 0.005 < ceil: i += 1
    return min(ceil, i * 0.005 + 0.05)
spans = []
for ph in phr:
    k0, k1 = ph[0], ph[-1]
    lo = NW[k0 - 1][2] if k0 > 0 else 0.0
    hi = NW[k1 + 1][1] if k1 + 1 < len(NW) else len(x) / SR
    a = onset(NW[k0][1], lo); b = offset(max(NW[k1][2] - 0.05, NW[k1][1]), hi)
    spans.append((a, b, NW[k0][1]))

# Harish: "shuttering in some places" = cuts between phrases where the new take has NO pause (hard splice mid-speech).
# Merge such phrases into one chunk: every cut now falls in a real silence of the new take.
def silent_gap(a, b):
    i0, i1 = int(a / 0.005), int(b / 0.005)
    run = best = 0
    for k in range(i0, max(i0, i1)):
        run = run + 1 if not xv[min(k, len(xv) - 1)] else 0; best = max(best, run)
    return best * 0.005
chunks, cs = [], [phr[0]]
for prev, ph, sp_prev, sp in zip(phr, phr[1:], spans, spans[1:]):
    if silent_gap(NW[prev[-1]][1], NW[ph[0]][2]) >= 0.06: chunks.append(cs); cs = [ph]
    else: cs.append(ph)
chunks.append(cs)
phr2, spans2 = [], []
i = 0
for c in chunks:
    phr2.append([k for ph in c for k in ph]); spans2.append((spans[i][0], spans[i + len(c) - 1][1], spans[i][2])); i += len(c)
print(len(phr), 'phrases ->', len(phr2), 'chunks cut only at real pauses')
phr, spans = phr2, spans2

# one global tempo so phrases fit their slots (slot = caption start .. next caption start - 25 ms)
slots = [((OW[ph[-1] + 1][0] if ph[-1] + 1 < len(OW) else OLD_END) - 0.025) - OW[ph[0]][0] for ph in phr]
need = np.array([(b - a) / sl for (a, b, _), sl in zip(spans, slots)])
tempo = float(np.clip(np.percentile(need, 75), 1.0, 1.35))
print('global tempo %.3f (phrase/slot ratio median %.2f p75 %.2f)' % (tempo, np.median(need), np.percentile(need, 75)))
sf.write('/tmp/pp_in.wav', x, SR)
subprocess.run(['rubberband', '-3', '-q', '-p', str(SEMI), '-T', f'{tempo:.4f}', '/tmp/pp_in.wav', '/tmp/pp_proc.wav'],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
if PCORR:
    subprocess.run(['rubberband', '-3', '-q', '-F', '-p', str(PCORR), '/tmp/pp_proc.wav', '/tmp/pp_proc2.wav'],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(['mv', '/tmp/pp_proc2.wav', '/tmp/pp_proc.wav'], check=True)
y, _ = sf.read('/tmp/pp_proc.wav')
outbuf = np.zeros(int(OLD_END * SR) + SR)
squeezed = []
dup_fixed = []
cursor = 0.0; prev_tail = 0.0
for n, (ph, (a, b, w0)) in enumerate(zip(phr, spans)):
    # keep 60 ms of the take's own room tone on both sides, so chunks overlap and crossfade instead of
    # leaving short digital-silence holes between them (those holes read as stutter)
    # ...but never past the middle of the take's gap to the neighbouring chunk: a tail that reached into the next
    # chunk's first sound played that sound twice (= the stutter Harish heard)
    lo = (spans[n - 1][1] + a) / 2 / tempo if n > 0 else 0.0
    hi = (b + spans[n + 1][0]) / 2 / tempo if n + 1 < len(spans) else len(y) / SR
    a2, b2, w2 = max(lo, a / tempo - 0.06), min(hi, b / tempo + 0.06), w0 / tempo
    if n > 0 and a / tempo - 0.06 < (spans[n - 1][1] + 0.06 * tempo) / tempo: dup_fixed.append(round(OW[ph[0]][0], 2))
    seg = y[int(a2 * SR): int(b2 * SR)].copy()
    lead = w2 - a2
    head = a / tempo - a2                                     # room tone kept before this chunk's first sound
    start = max(OW[ph[0]][0] - lead, cursor - min(head, prev_tail))   # only room tone ever overlaps (crossfade)
    nxt = OW[phr[n + 1][0]][0] if n + 1 < len(phr) else OLD_END
    # may run up to 0.2 s past the next caption start (the next phrase then starts a bit late); beyond that, squeeze
    room = nxt + (0.2 if n + 1 < len(phr) else -0.02) - start
    if len(seg) / SR > room:
        squeezed.append(round(room / (len(seg) / SR), 2))
        sf.write('/tmp/pp_seg.wav', seg, SR)
        subprocess.run(['rubberband', '-3', '-q', '-D', f'{room:.4f}', '/tmp/pp_seg.wav', '/tmp/pp_seg2.wav'],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        seg, _ = sf.read('/tmp/pp_seg2.wav')
    f = int(0.04 * SR); seg[:f] *= np.sin(np.linspace(0, np.pi / 2, f)); seg[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))
    i = int(start * SR); outbuf[i: i + len(seg)] += seg[: len(outbuf) - i]
    cursor = start + len(seg) / SR
    prev_tail = b2 - b / tempo
outbuf = outbuf[: int(OLD_END * SR)]
print(len(phr), 'chunks,', len(squeezed), 'squeezed (ratios', sorted(squeezed), ')')
print(len(dup_fixed), 'joins where the old tails overlapped (doubled sound), now clean, at', dup_fixed)
sf.write('/tmp/pp_out.wav', outbuf / (np.abs(outbuf).max() + 1e-9) * 0.9, SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/pp_out.wav', '-ar', '48000', '-ac', '1', out], check=True)
print('wrote', out)
