"""BLENDER PYTHON s10_cmp9.py video.mp4 clips.json lastpicture [clipfrom clipto]  : the camera as the viewer sees it, from the finished video (same measure for Short 9 and Short 10)
Every pair of neighbour pictures: slide x, slide y, zoom, roll fitted to 60 patches. Per clip, in % of picture height a second:
flow = middle movement; zoom = %/s; roll = degrees/s; one = share of the slide that goes one way (1 = one sweep, low = there and back); even = slowest third / middle"""
import sys, json, subprocess, numpy as np
F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"; W, H, B = 216, 384, 36
v, J, last = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8")), int(sys.argv[3]); J = J if isinstance(J, list) else J["clips"]; S = [c["startFrame"] for c in J] + [last]
p = subprocess.Popen([F + r"\ffmpeg.exe", "-v", "error", "-threads", "3", "-i", v, "-vf", f"scale={W}:{H},format=gray", "-f", "image2pipe", "-c:v", "rawvideo", "-"], stdout=subprocess.PIPE, cwd=F)
win = np.outer(np.hanning(B), np.hanning(B)); YX = [(y, x) for y in range(0, H - B + 1, 38) for x in range(0, W - B + 1, B)]; cy = np.array([y + B / 2 - H / 2 for y, x in YX]); cx = np.array([x + B / 2 - W / 2 for y, x in YX])
cap = (cy > H * .13) & (cy < H * .24) # captions
def pre(a): q = np.stack([a[y:y + B, x:x + B] for y, x in YX]).astype(np.float32); return q.std((1, 2)) > 6, np.fft.fft2((q - q.mean((1, 2), keepdims=True)) * win)
def fit(A, C):
    ok = A[0] & ~cap
    if ok.sum() < 12: return None
    G = A[1].conj() * C[1]; c = np.fft.ifft2(G / (np.abs(G) + 1e-3)).real; k = c.reshape(len(c), -1).argmax(1); y, x = k // B, k % B; i = np.arange(len(c))
    def sub(l, m, r): d = l - 2 * m + r; return np.where(np.abs(d) > 1e-9, .5 * (l - r) / np.where(np.abs(d) > 1e-9, d, 1), 0)
    dy = y + sub(c[i, (y - 1) % B, x], c[i, y, x], c[i, (y + 1) % B, x]); dx = x + sub(c[i, y, (x - 1) % B], c[i, y, x], c[i, y, (x + 1) % B]); dy = np.where(dy > B / 2, dy - B, dy); dx = np.where(dx > B / 2, dx - B, dx)
    m = float(np.median(np.hypot(dx, dy)[ok])); M = np.concatenate([np.stack([np.ones(60), 0 * cx, cx, -cy], 1), np.stack([0 * cx, np.ones(60), cy, cx], 1)]); b = np.concatenate([dx, dy]); w = np.concatenate([ok, ok]).astype(float)
    for _ in range(8): q = np.linalg.lstsq(M * w[:, None], b * w, rcond=None)[0]; r = np.abs(M @ q - b); r = np.hypot(r[:60], r[60:]); w = np.concatenate([ok / np.maximum(r, .3)] * 2)
    return m, q[0], q[1], q[2], q[3]
n = W * H; L = []; old = None; f = 0; cuts = set(S)
while True:
    b = p.stdout.read(n)
    if len(b) < n: break
    A = pre(np.frombuffer(b, np.uint8).reshape(H, W)); L.append(None if old is None or f in cuts else fit(old, A)); old = A; f += 1
R = []; K = 100 * 30 / H
for i in range(len(S) - 1):
    q = np.array([x for x in L[S[i]:S[i + 1]] if x is not None])
    if len(q) < 4: R.append(None); continue
    m = q[:, 0] * K; s = np.hypot(q[:, 1], q[:, 2]); net = np.hypot(q[:, 1].sum(), q[:, 2].sum()) / max(s.sum(), 1e-6); R.append((np.median(m), np.median(np.abs(q[:, 3])) * 3000, np.median(np.abs(q[:, 4])) * 30 * 57.3, net, np.percentile(m, 20) / max(np.median(m), .1)))
print("clip: flow zoom roll one even")
print(" ".join(f"{i + 1}:{r[0]:.0f}/{r[1]:.0f}/{r[2]:.1f}/{r[3]:.2f}" for i, r in enumerate(R) if r))
Z = np.array([r for r in R if r]); print("MIDDLE flow %.1f  zoom %.1f  roll %.2f  one %.2f  even %.2f" % tuple(np.median(Z, 0)), "| quarter / three quarters flow", np.percentile(Z[:, 0], [10, 25, 75, 90]).round(1), "roll", np.percentile(Z[:, 2], [25, 75]).round(2), "| clips with one < .6:", int((Z[:, 3] < .6).sum()), "of", len(Z))
