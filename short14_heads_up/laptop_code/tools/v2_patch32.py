"""Run once. Recorder: a long rest whenever the place OR the time of day changes (a new sky needs seconds to load: clip 8 showed the old blue sky). Every run first ends a film that is still playing. Clip 8: the children leave slower, so they stay in the picture longer."""
import json
R = r"SHORT14_FOLDER" + "\\"
def ed(p, L):
    t = open(R + p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (p, a[:80], t.count(a)); t = t.replace(a, b)
    return p, t
OUT = [ed("tools\\s12_rec.py", [("far if not k or place(n) != place(p) or f in (275, 321, 679) else soft", "far if not k or _pl[n - 1] != _pl[p - 1] or cut[n - 1] in (275, 321, 679) or cut[p - 1] in (275, 321, 679) else soft")]),
       ed("src\\T12a.luau", [("math.max(0, t - st - .2) * 9.5", "math.max(0, t - st - .2) * 4.6")])]
for p, t in OUT: open(R + p, "w", encoding="utf-8", newline="\n").write(t)
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; P = [c["place"] for c in C]
print("ok; changes of place or time of day:", sum(a != b for a, b in zip(P, P[1:])))
