"""BLENDER PYTHON s10_cam3.py video.mp4 shots.json [name] : THE CAMERA CHECK, for every film, all numbers in % of the picture WIDTH a second.
shots.json = list of first pictures of the camera shots, with the last picture + 1 at the end. Per shot, for the first / middle / last third: speed, slide x, slide y, zoom, roll.
Also: PLAIN = pictures without detail (the camera is in a wall or looks at nothing); every one must be repaired. Writes <name>.csv next to the video."""
import sys, json, subprocess, numpy as np
F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"; W, H, B = 216, 384, 36
v, S = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
p = open(v, "rb") if v.endswith(".raw") else subprocess.Popen([F + r"\ffmpeg.exe", "-v", "error", "-threads", "3", "-i", v, "-vf", f"scale={W}:{H},format=gray", "-f", "image2pipe", "-c:v", "rawvideo", "-"], stdout=subprocess.PIPE, cwd=F)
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
n = W * H; L = []; old = None; f = 0; cuts = set(S); D = []
while True:
    b = (p if v.endswith(".raw") else p.stdout).read(n)
    if len(b) < n: break
    g = np.frombuffer(b, np.uint8).reshape(H, W); A = pre(g); L.append(None if old is None or f in cuts else fit(old, A)); old = A; f += 1
    e = g.astype(np.float32); D.append(float((np.stack([e[y:y + B, x:x + B] for y, x in YX]).std((1, 2))[~cap] > 6).mean()))
K = 100 * 30 / W; med = lambda z: float(np.median(z)) if len(z) else 0.0
rows = ["shot,first,seconds,speed1,speed2,speed3,x1,x2,x3,y1,y2,y3,zoom1,zoom2,zoom3,roll1,roll2,roll3,one way,turns back"]; Z = []
for i in range(len(S) - 1):
    if S[i] >= len(L): break
    q = [x for x in L[S[i]:S[i + 1]] if x is not None]
    if len(q) < 6: continue
    q = np.array(q); P = np.array_split(q, 3); c = [[med(t[:, 0]) * K for t in P], [med(t[:, 1]) * K for t in P], [med(t[:, 2]) * K for t in P], [med(t[:, 3]) * 3000 for t in P], [med(t[:, 4]) * 1719 for t in P]]
    s = np.hypot(q[:, 1], q[:, 2]); one = np.hypot(q[:, 1].sum(), q[:, 2].sum()) / max(s.sum(), 1e-6); back = sum(1 for k in (1, 2) if c[k][0] * c[k][2] < 0 and min(abs(c[k][0]), abs(c[k][2])) > 12)
    Z.append(c[0] + [one, (S[i + 1] - S[i]) / 30]); rows.append(f"{i + 1},{S[i]},{(S[i + 1] - S[i]) / 30:.2f}," + ",".join(f"{x:.0f}" for k in c for x in k) + f",{one:.2f},{back}")
print("\n".join(rows)); Z = np.array(Z); print("MIDDLE of all shots: speed first / middle / last third %.0f / %.0f / %.0f, one way %.2f, seconds %.2f" % tuple(np.median(Z, 0)))
bad = [i for i, d in enumerate(D) if d < .22]; print("PLAIN pictures:", bad or "none", "| lowest detail %.2f in picture %d" % (min(D), int(np.argmin(D))))
open(v.rsplit(".", 1)[0] + "_camera.csv", "w").write("\n".join(rows))
