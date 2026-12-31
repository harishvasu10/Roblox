"""(Blender's python) v2_passes.py [first last] [folder] : does every 3rd picture (pass 1) fit between its neighbours? For each shot and each small block: |picture n - middle of n-1 and n+1| for n mod 3 = 0 against the same for the others. A block that is off only in pass 1 = the scene differed. -> look/passes.json"""
import sys, os, json, time
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
R = "SHORT14_FOLDER/"; A = int(sys.argv[1]) if len(sys.argv) > 1 else 0; Z = int(sys.argv[2]) if len(sys.argv) > 2 else 5229; D = R + (sys.argv[3] if len(sys.argv) > 3 else "frames_k2") + "/"; t0 = time.time()
S = json.load(open(R + "kit_v2b/winner_pays_camera_v2_frames.json", encoding="utf-8")); S = S if isinstance(S, list) else S["shots"]; cut = {c["startFrame"] for c in json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8"))}
def rd(i):
    try: im = Image.open(D + f"{i:04d}.jpg")
    except OSError: return None
    im.draft("RGB", (225, 400)); return np.asarray(im.convert("RGB").resize((180, 320), Image.BOX)).astype(np.float32)
with ThreadPoolExecutor(6) as ex: P = dict(zip(range(A, Z), ex.map(rd, range(A, Z))))
print("read", round(time.time() - t0), "s", flush=True); out = []
for s in S:
    a, b = max(s["startFrame"], A), min(s["endFrame"], Z); g = {0: [], 1: [], 2: []}
    for n in range(a + 1, b - 1):
        if n in cut or n + 1 in cut or any(P.get(k) is None for k in (n - 1, n, n + 1)): continue
        e = np.abs(P[n] - (P[n - 1] + P[n + 1]) / 2).mean(2).reshape(32, 10, 18, 10).mean((1, 3)); e = np.maximum(e - .35 * np.abs(P[n + 1] - P[n - 1]).mean(2).reshape(32, 10, 18, 10).mean((1, 3)), 0); g[n % 3].append(e)
    if not all(len(v) >= 2 for v in g.values()): continue
    m = [np.median(np.stack(g[k]), 0) for k in range(3)]; off = m[0] - 1.5 * np.maximum(m[1], m[2]) ; oth = max(((m[1] - 1.5 * np.maximum(m[0], m[2])) > 1.2).sum(), ((m[2] - 1.5 * np.maximum(m[0], m[1])) > 1.2).sum()); k = int((off > 1.2).sum()); y, x = np.unravel_index(off.argmax(), off.shape)
    out.append((s["n"], s["clips"][0], s["clips"][1], a, b, k, int(oth), round(float(off.max()), 1), round((x + .5) / 18, 2), round((y + .5) / 32, 2)))
json.dump(out, open(R + f"look/passes_{A}.json", "w")); bad = [q for q in out if q[5] >= 2]
print("shots", len(out), "with a difference between the passes:", len(bad)); [print(f"  shot {q[0]} clips {q[1]}-{q[2]} pictures {q[3]}-{q[4]}: {q[5]} of 576 blocks differ in pass 1 (others {q[6]}), most {q[7]} at x {q[8]} y {q[9]}") for q in bad]
print(round(time.time() - t0), "s")
