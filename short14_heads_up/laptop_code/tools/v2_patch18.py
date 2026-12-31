"""clip 4 (113-162) and clip 7 (220-274): whole head in the picture. First pictures go to frames_v2_first, so the next pass films them again."""
import os, shutil
R = r"SHORT14_FOLDER" + "\\"; p = R + "src/T12a.luau"; t = open(p, encoding="utf-8").read()
for a, b in [("MA(lerp(-1.5, -1.2, u), lerp(1.4, 2.6, u), 11.4), nil, {sizeMul = lerp(.94, .64, u)", "MA(lerp(-2.7, -1.5, u), lerp(1.4, 2.6, u), 11.4), nil, {sizeMul = lerp(.80, .62, u)"),
             ("{sizeMul = lerp(.80, .60, snap(u, .1, .6)), look = lerp(0, .36, snap(u, .08, .55))", "{sizeMul = lerp(.78, .50, snap(u, .02, .42)), look = lerp(0, .38, snap(u, .02, .40))")]:
    assert t.count(a) == 1, a; t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t)
os.makedirs(R + "frames_v2_first", exist_ok=True); n = 0
for f in list(range(113, 163)) + list(range(220, 275)):
    q = R + f"frames_v2/{f:04d}.jpg"
    if os.path.exists(q): shutil.move(q, R + f"frames_v2_first/{f:04d}.jpg"); n += 1
print("moved", n)
