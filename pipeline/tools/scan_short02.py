"""Frame-diff glitch scan: flags frames that jump much more than their neighbours inside a shot (pops, hops, flicker).
Usage: python3 tools/scan_short02.py <frames_dir>"""
import subprocess, sys
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from cut_short02_clips import shots
fr = sys.argv[1]
raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-framerate', '30', '-i', f'{fr}/f_%04d.png', '-vf', 'scale=135:240,format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, 240, 135).astype(np.float32)
d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))      # d[i] = change from frame i to i+1
cuts = {f0 for f0, _, _, _ in shots()}
names = {f: fn for f0, f1, _, fn in shots() for f in range(f0, f1)}
for i in range(len(d)):
    if i + 1 in cuts: continue
    lo, hi = max(0, i - 6), min(len(d), i + 7)
    nb = [d[j] for j in range(lo, hi) if j != i and j + 1 not in cuts]
    med = float(np.median(nb)) if nb else 0
    if d[i] > 2.0 and d[i] > 4 * max(med, 0.3):
        print(f'{i + 1} {names.get(i + 1)} diff {d[i]:.1f} med {med:.2f}')
