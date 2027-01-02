# plan.txt + approved voice -> clip list, exact words, camera plan. Edit plan.txt, run again.
import json, re, difflib, subprocess, os, sys
from collections import Counter
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.dirname(H); R = os.path.dirname(O); N = 'freeze_tag'
S = open(R + '/script/voice_v5.txt').read(); tok = S.split()
W = json.load(open(R + f'/voice/{N}_word_times.json')); wav = R + f'/voice/{N}_voice_adam_1.35x.wav'
n = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
M = []; i = 0
while i < len(W):          # join words the listening tool split
    a = list(W[i])
    if n(a[2]) in ('7','24','25'): a[2] = {'7':'seven','24':'twentyfour','25':'twentyfive'}[n(a[2])]
    if i + 1 < len(W) and n(a[2]) + n(W[i + 1][2]) in ('undermaw', 'potholes', 'bedtime'):
        a[1] = W[i + 1][1]; a[2] += W[i + 1][2]; i += 1
    M.append(a); i += 1
A = [n(t) for t in tok]; B = [n(w[2]) for w in M]; st = [None] * len(tok); en = [None] * len(tok)
for o, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
    if o == 'equal' or (o == 'replace' and j - i == l - k):
        for a in range(j - i): st[i + a], en[i + a] = M[k + a][:2]
for k in range(len(tok) - 1):   # a word the listener swallowed ('a hundred' heard as 100)
    if st[k] is None and tok[k] == 'a': st[k] = st[k + 1]; en[k] = st[k] + .1; st[k + 1] += .12
assert None not in st, [tok[k] for k in range(len(tok)) if st[k] is None]
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4')
loud = 20 * np.log10(np.sqrt((x[:len(x) // 160 * 160].reshape(-1, 160) ** 2).mean(1)) + 1e-6) > -34
gaps = []; i = 0
while i < len(loud):
    j = i
    while j < len(loud) and not loud[j]: j += 1
    if j - i >= 7: gaps.append((i / 100, j / 100))
    i = max(j, i + 1)
MANUAL = json.load(open(H + '/word_fixes.json')) if os.path.exists(H + '/word_fixes.json') else {}
for k in range(1, len(tok)):   # a word after a punctuation mark starts where the sound starts again
    if tok[k - 1].rstrip('"')[-1] in '.,!?' and tok[k - 1] != 'Mrs.':
        c = [g for g in gaps if abs(g[1] - st[k]) < .75 and g[1] > st[k - 1] + .08 and (k + 1 >= len(tok) or g[1] < st[k + 1] + (.35 if st[k] <= g[0] else 0))]
        if c:
            g = min(c, key=lambda g: abs(g[1] - st[k]))
            if abs(g[1] - st[k]) > .12: print(f'{k} {tok[k-1]} | {tok[k]}: {st[k]:.2f} -> {g[1]:.2f}')
            st[k] = g[1]
for q, t in MANUAL.items(): st[int(q)] = t
for k in range(1, len(tok)):
    if st[k] <= st[k - 1]: print('order', k, tok[k - 1:k + 1], st[k - 1], st[k]); st[k] = st[k - 1] + .06
END = round(len(x) / 16000 * 30) + 18   # 0.6 s after the last word: both hands stay together
WHO = {'Mom, your':'hero','Best heater in town," she':'mom','Let\'s make':'rattlecoat','I tag only':'rattlecoat','But the night':'rattlecoat','I\'m warm':'mom','Ugh':'rattlecoat','Empty':'rattlecoat','Tag':'hero','You can\'t':'hero','We have':'hero','Who put':'grandpa','Your feet':'mom'}
spk = ['narrator'] * len(tok); c = 0; pos = []
for t in tok: a = S.index(t, c); pos.append(a); c = a + len(t)
for m in re.finditer(r'"([^"]*)"', S):
    w = [('mom' if 'she' in S[m.end():m.end()+5] else 'hero')] if m[1].startswith('Best heater') else [v for q, v in WHO.items() if m[1].startswith(q)]; assert len(w) == 1, m[1]
    for i, a in enumerate(pos):
        if m.start() <= a < m.end(): spk[i] = w[0]
MV = json.load(open(O + '/sens_moves.json'))['moves']
C = []; T = []; p = 0; place = None
for l in open(H + '/plan.txt'):
    l = l.rstrip('\n')
    if not l or l[0] == '#': continue
    f = l.split('|')
    if f[0] == 'P': place = f[1]; continue
    assert len(f) == 9 or f[3] == '+', (len(f), l)
    w = f[0].split(); assert [n(q) for q in w] == A[p:p + len(w)], f[0]
    C.append(dict(n=len(C) + 1, startFrame=0 if p == 0 else max(0, round(st[p] * 30) - 1), words=' '.join(tok[p:p + len(w)]), place=place, picture=f[1], faces=f[2], speaker=sorted({spk[k] for k in range(p, p + len(w))}))); p += len(w)
    if f[3] == '+': assert T[-1]['place'] == place; T[-1]['clips'][1] = len(C); continue
    t = dict(clips=[len(C)] * 2, emotion=f[3], move=f[4], A=f[5], why=f[1], reason=f[8], place=place)
    if f[6]: t['B'] = f[6]
    if 'reverse' in f[7]: t['reverse'] = True
    if 'keep' in f[7]: t['emotionWhy'] = f[8]
    if re.search(r'\bm\b', f[7]): t['mirror'] = True
    if q := re.search(r'x([\d.]+)', f[7]): t['sizeMul'] = float(q[1])
    ks = max(k.get('size', 0) for k in MV[t['move']]['keys'])   # whole bodies with feet: nobody taller than 50 % of the picture, faces too (the owner 30 Dec 23:32 IST: 25 % free above and below)
    if 'sizeMul' not in t and ks > .50: t['sizeMul'] = round(.50 / ks, 2)
    T.append(t)
assert p == len(tok), (p, len(tok))
for a, b in zip(C, C[1:] + [None]):
    a['endFrame'] = b['startFrame'] if b else END; a['start'] = round(a['startFrame'] / 30, 3); a['end'] = round(a['endFrame'] / 30, 3); a['text'] = a['words']
D = [(c['endFrame'] - c['startFrame']) / 30 for c in C]
print(len(C), 'clips', len(T), 'shots', END, 'frames, avg clip', round(sum(D) / len(D), 2), 'places', len({c['place'].split(',')[0] for c in C}))
print('short', [(c['n'], c['words'], round(d, 2)) for c, d in zip(C, D) if d < .62]); print('long', [(c['n'], c['words'], round(d, 2)) for c, d in zip(C, D) if d > 1.9])
P = Counter()
for c, d in zip(C, D):
    q = c['place'].split(',')[-1].strip(); P[q] += d
print({k: f'{v:.0f}s {v / sum(D):.0%}' for k, v in P.items()}); print(Counter(t['move'] for t in T).most_common())
json.dump(C, open(O + f'/{N}_full_clips.json', 'w'), indent=0, ensure_ascii=False)
json.dump([dict(start=round(st[k], 3), end=round(st[k + 1] if k + 1 < len(tok) and st[k + 1] - en[k] < .35 else min(max(en[k], st[k]) + .15, END / 30), 3), word=tok[k], speaker=spk[k]) for k in range(len(tok))], open(O + f'/{N}_words_exact.json', 'w'), indent=0, ensure_ascii=False)
json.dump({'takes': T}, open(O + f'/{N}_camera.json', 'w'), indent=1, ensure_ascii=False)
o = [f'# (*15*) Freeze Tag (83): clip and camera plan\n\n{len(C)} clips in {len(T)} shots, {END} frames at 30 fps, {END / 30:.1f} s, {sum(D) / len(T):.2f} s per shot. Times come from the approved voice. Exact frames: `{N}_full_clips.json`. Moves: `sens_moves.json`. m = mirrored push only, the sides stay as in the floor plan of STUDIO_BRIEF.md. x1.2 = subject 1.2 times bigger than the move says.\n']; pl = None
for i, t in enumerate(T, 1):
    if t['place'] != pl: pl = t['place']; o.append(f'\n## {pl}\n\n| Shot | Clip | Start | Sec | Words | What we see | Faces | Feeling | Camera move | Main > second | Why this move |\n|---|---|---|---|---|---|---|---|---|---|---|')
    for k in range(t['clips'][0], t['clips'][1] + 1):
        c = C[k - 1]; f = k == t['clips'][0]
        o.append(f"| {i} | {k} | {int(c['start'] // 60)}:{c['start'] % 60:05.2f} | {D[k - 1]:.2f} | {c['words']} | {c['picture']} | {c['faces']} | " + (f"{t['emotion']} | {t['move']}{' reversed' if t.get('reverse') else ''}{' m' if t.get('mirror') else ''}{' x' + str(t['sizeMul']) if 'sizeMul' in t else ''} | {t['A']}{' > ' + t['B'] if 'B' in t else ''} | {t['reason']} |" if f else '| same shot goes on | | |'))
open(O + f'/{N}_plan.md', 'w').write('\n'.join(o) + '\n')
