"""Frame QA for a finished render: black frames, single-frame spikes, missing frames.
Usage: python3 flicker_scan.py FRAMES_DIR N_FRAMES   (caches 54x96 greys in FRAMES_DIR/../qa_small)"""
import os, sys, numpy as np
from PIL import Image
D, N = sys.argv[1], int(sys.argv[2]); S = os.path.join(D, '..', 'qa_small'); os.makedirs(S, exist_ok=True)
for k in range(N):
    f, o = f'{D}/f_{k:04d}.png', f'{S}/{k:04d}.npy'
    if os.path.exists(o) or not os.path.exists(f): continue
    im = Image.open(f); im.draft('L', (54, 96)); np.save(o, np.asarray(im.convert('L').resize((54, 96)), dtype=np.uint8))
A = {k: np.load(f'{S}/{k:04d}.npy').astype(np.float32) for k in range(N) if os.path.exists(f'{S}/{k:04d}.npy')}
print('missing (F#):', [k + 1 for k in range(N) if k not in A][:50])
print('black (F#):', [k + 1 for k in A if A[k].mean() < 3 or np.concatenate([A[k][:55], A[k][73:]]).mean() < 4])
sp = []
for k in A:
    if k - 1 in A and k + 1 in A:
        a = np.abs(A[k] - A[k - 1]).mean(); b = np.abs(A[k + 1] - A[k]).mean(); c = np.abs(A[k + 1] - A[k - 1]).mean()
        if a > 8 and b > 8 and c < 0.5 * min(a, b): sp.append(k + 1)
print('one-frame spikes (F#):', sp)
print('tiny PNGs (lost WebGL context):', [f for f in os.listdir(D) if os.path.getsize(os.path.join(D, f)) < 300_000][:20])
