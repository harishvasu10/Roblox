import json, math, os
from PIL import Image
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; cut = json.load(open(R + "source/cuts.json")); S = [math.ceil(c * 30 - 1e-3) for c in cut]
P = {}
def m(f):
    if f not in P:
        p = R + f"frames_final/{f:04d}.jpg"; P[f] = Image.open(p).convert("RGB").resize((9, 16), Image.BOX).tobytes() if os.path.exists(p) else None
    return P[f]
def df(a, b): return sum(abs(x - y) for x, y in zip(a, b)) / len(a)
for k in range(122):
    fr = [f for f in range(S[k], min(S[k + 1], 4073)) if m(f)]; d = [(round(df(m(a), m(b)), 1), b) for a, b in zip(fr, fr[1:])]
    if not d: continue
    med = sorted(x for x, _ in d)[len(d) // 2]; big = [(x, f - S[k]) for x, f in d if x > 7 and x > 3.5 * med]
    if big: print("clip", k + 1, "start", S[k], "median", med, "jumps", big[:8])
print("missing now", [f for f in range(4073) if not m(f)][:12])
