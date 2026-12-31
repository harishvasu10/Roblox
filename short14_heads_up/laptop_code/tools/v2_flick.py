"""python bf_flick.py frames_v1 [from to]: pictures that flash, are black, stand still or do not fit between their neighbours"""
import sys, os, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops, ImageStat
R = r"SHORT14_FOLDER" + "\\"; D = R + sys.argv[1] + "\\"; a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 5070)
S = [c["startFrame"] for c in json.load(open(R + "kit/studio_brief/butterfingers_full_clips.json", encoding="utf-8"))] + [5070]
def th(i):
    p = D + f"{i:04d}.jpg"
    if not os.path.exists(p): return None
    try: im = Image.open(p); assert im.size == (1800, 3200); im.draft("RGB", (135, 240)); return im.convert("RGB").resize((68, 120), Image.BOX)
    except Exception as x: return "bad " + str(x)
with ThreadPoolExecutor(8) as ex: T = list(ex.map(th, range(a, b)))
miss = [a + i for i, t in enumerate(T) if t is None]; bad = [a + i for i, t in enumerate(T) if isinstance(t, str)]; print("missing", len(miss), miss[:40], "broken", bad)
d = lambda x, y: sum(ImageStat.Stat(ImageChops.difference(x, y)).mean) / 3; L = lambda x: sum(ImageStat.Stat(x).mean) / 3; out = []; still = {}
for n in range(155):
    F = [i for i in range(max(a, S[n]), min(b, S[n + 1])) if isinstance(T[i - a], Image.Image)]
    for i in F:
        if L(T[i - a]) < 12: out.append((i, n + 1, "dark"))
    for p, q, r in zip(F, F[1:], F[2:]):
        x, y, z = d(T[p - a], T[q - a]), d(T[q - a], T[r - a]), d(T[p - a], T[r - a])
        if min(x, y) > 2.2 and z < .6 * min(x, y): out.append((q, n + 1, f"jumps {x:.1f} {y:.1f} {z:.1f}"))
        if abs(L(T[q - a]) - (L(T[p - a]) + L(T[r - a])) / 2) > 2.5: out.append((q, n + 1, f"flash {L(T[p-a]):.0f} {L(T[q-a]):.0f} {L(T[r-a]):.0f}"))
        if x < .012: still[n + 1] = still.get(n + 1, 0) + 1
print("remarks", len(out)); [print(*o) for o in out]; print("still pictures per clip", still)