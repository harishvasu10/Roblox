# lightcheck.py <from> <to> : every clip's mean colour in the 4K pictures against the approved review film; writes the clips that differ more than usual, and single pictures that differ from both neighbours more than the review does
import sys, os, re, subprocess, numpy as np
from PIL import Image
R = r'C:\Users\HP\Downloads\roblox_studio_short16'; A, B = int(sys.argv[1]), int(sys.argv[2])
F = [int(x) for x in re.search(r'E\.F = \{([\d,]+)\}', open(R + r'\tools\film\TiltStage.luau', encoding='utf8').read())[1].split(',')]
v = R + r'\rec\review54.npy'
if not os.path.exists(v):
    b = subprocess.run([R + r'\ffmpeg\bin\ffmpeg.exe', '-v', 'error', '-i', R + r'\page\film3\tilt_full_review.mp4', '-vf', 'scale=54:96:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE).stdout
    np.save(v, np.frombuffer(b, np.uint8).reshape(-1, 96, 54, 3))
o = np.load(v)[:, :66].astype(np.float32); n = {}
for f in range(A, B + 1):
    p = R + rf'\rec\film4k\{f:04d}.jpg'
    if os.path.exists(p): im = Image.open(p); im.draft('RGB', (270, 480)); n[f] = np.asarray(im.convert('RGB').resize((54, 96), Image.BOX)).astype(np.float32)[:66]
print(len(n), 'of', B - A + 1, 'pictures there, review has', len(o))
for i, f0 in enumerate(F[:-1]):
    k = [f for f in range(max(f0, A), min(F[i + 1], B + 1)) if f in n]
    if not k: continue
    d = np.mean([n[f].mean((0, 1)) - o[f].mean((0, 1)) for f in k], 0); w = np.mean([abs(n[f] - o[f]).mean() for f in k])
    if abs(d - [6, 6, 5]).max() > 9 or w > 22: print(f'clip {i + 1} from {f0}: colour new-review {d.round(1)}, picture difference {w:.1f}')
bad = []
for f in n:
    if f - 1 in n and f + 1 in n and f not in F and f + 1 not in F:
        m = (n[f - 1] + n[f + 1]) / 2; r = (o[f - 1] + o[f + 1]) / 2; x, y = abs(n[f] - m).mean(), abs(o[f] - r).mean()
        if x > y * 1.8 + 1.5: bad.append((f, round(float(x), 1), round(float(y), 1)))
print('single pictures out of line:', bad)
