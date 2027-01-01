# every short range that was filmed in a later pass: does its colour jump against the pictures before and after?
import re, os, numpy as np
from PIL import Image
R = r'C:\Users\HP\Downloads\roblox_studio_short16'
F = set(int(x) for x in re.search(r'E\.F = \{([\d,]+)\}', open(R + r'\tools\film\TiltStage.luau', encoding='utf8').read())[1].split(','))
t = open(R + r'\rec\film4k_run.log', encoding='utf8', errors='ignore').read(); S = {}
for l in re.findall(r'(?:street|room) : ([\d,\-]+)', t):
    for a, b in re.findall(r'(\d+)-(\d+)', l):
        if int(b) - int(a) < 12: S[(int(a), int(b))] = 1
def g(n):
    p = R + rf'\rec\film4k\{n:04d}.jpg'
    if not os.path.exists(p): return None
    im = Image.open(p); im.draft('RGB', (270, 480)); return np.asarray(im.convert('RGB').resize((27, 48), Image.BOX)).astype(float)
bad = []
for a, b in sorted(S):
    w = [g(n) for n in range(a - 2, b + 3)]
    if any(x is None for x in w): continue
    m = [x.mean((0, 1)) for x in w]; k = len(w)
    for i, j in ((1, 2), (k - 3, k - 2)):
        n = a - 2 + j
        if n in F: continue
        step = m[j] - m[i]; usual = ((m[1] - m[0]) + (m[-1] - m[-2])) / 2
        if abs(step - usual).max() > 1.6: bad.append((n, [round(float(v), 1) for v in step], 'usual', [round(float(v), 1) for v in usual]))
print(len(S), 'short ranges; jumps:'); [print(x) for x in bad]
