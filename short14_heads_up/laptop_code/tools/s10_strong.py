"""python s10_strong.py : stronger cameras for the calm shots only -> src/Auto10s.luau, src/Shots10s.luau, source/film/strong.json. Auto10 / Shots10 stay as they are.
Fields 12, 13 of a row = drift of the whole picture, % of the picture width per second (right / down). Size and direction come from the measured movement (slide_frames_v4.json), so that drift and background add up."""
import re, json, math, statistics as st
R = "SHORT14_FOLDER/"
S = [c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))] + [4993]
M = json.load(open(R + "source/film/slide_frames_v4.json")); V = {int(k): v for k, v in M["speed"].items()}; XY = {int(k): v for k, v in M["xy"].items()}
CALM = set(range(120, 122)) | set(range(125, 129)) | {146} | set(range(172, 185)); DONE = {7, 8, 34, 39, 130, 144, 145, 154, 156, 158, 159}
# people who drifted out of the picture in the first check: part of the drift that stays, shift x, shift y (picture points); the slide makes up for it
FIX = {46: (.6, 35, 0), 50: (.4, 70, 0), 51: (.5, -110, 0), 55: (.4, 60, 0), 56: (.2, 40, 0), 63: (.4, 60, 0), 81: (.8, 0, 0), 106: (.3, 80, 0), 117: (.2, 70, 0), 118: (.4, 70, 0), 122: (.7, 40, 0), 127: (.3, 50, 0), 129: (.5, -80, 0), 132: (.7, -50, 0), 170: (1, -130, 0), 171: (1, -40, 0), 175: (.5, -60, 0), 176: (.5, 50, 0), 179: (.5, 50, 0)}
def cl(a, b): return range(a, b + 1)
def drift(a, b, D, k): # -> x, y
    q = [XY[c] for c in cl(a, b) if c in XY]; mx, my = (st.mean(v[0] for v in q), st.mean(v[1] for v in q)) if q else (0, 0); T = 8 if a in CALM else 14.5
    sx = (1 if mx > 0 else -1) if abs(mx) > 1.2 else (1 if k % 2 else -1); sy = 1 if my >= 0 else -1; dy = 0 if abs(my) > 7 else min(3.5, 5 / D) * sy * (.5 if a in CALM else 1)
    dx = max(0, math.sqrt(max(0, T * T - (my + dy) ** 2)) - abs(mx)); return round(sx * min(dx, 12.5, 15 / D), 1), round(dy, 1)
t = open(R + "src/Auto10.luau", encoding="utf-8").read(); rows = [[float(x) for x in m.split(",")] for m in re.findall(r"\{([-\d., ]+)\}", t[t.index("return {") + 8:])]; assert len(rows) == 120
o = []
for r in rows:
    r = r + [0] * (11 - len(r))
    if r[0] == 148: a, b = r[:], r[:]; a[1] = 148; b[0] = 149; b[2] = -16; b[5] = 14; b[8] = 1; o += [a, b]
    else: o.append(r)
W = {149: None, 170: 24, 171: -24, 173: 20}; out, film = [], []
for k, r in enumerate(o):
    a, b = int(r[0]), int(r[1]); D = (S[b] - S[a - 1]) / 30; v = st.median([V[c] for c in cl(a, b) if c in V]); new = False
    if W.get(a): r[2] = W[a]
    if a not in DONE and v < (5 if a in CALM else 10): r += drift(a, b, D, k); new = True
    if a in FIX:
        g, sx, sy = FIX[a]; r[9] += sx; r[10] += sy
        if len(r) > 12:
            r[11] = round(r[11] * g, 1)
            if g < .7: r[5] = math.copysign(min(20, max(8, abs(r[5]) * (1.2 if a in CALM else 1.5))), r[5])
    if new or a in W: film.append([a, b, S[a - 1], S[b] - 1, v, r[11:]])
    out.append("{" + ", ".join(f"{x:.4g}" for x in r) + "}")
s = "-- Auto10 with a stronger camera in the calm shots (made by tools/s10_strong.py). Fields 12, 13 = drift of the picture, % of the width per second.\nreturn {\n"
for i in range(0, len(out), 5): s += "\t" + ", ".join(out[i:i + 5]) + (",\n" if i + 5 < len(out) else "}\n")
open(R + "src/Auto10s.luau", "w", encoding="utf-8", newline="\n").write(s)
q = open(R + "src/Shots10.luau", encoding="utf-8").read().split("\n"); k = 0
for i, l in enumerate(q):
    m = re.match(r"\t\{(\d+), (\d+), ", l)
    if not m: continue
    a, b = int(m[1]), int(m[2]); k += 1
    if a in (11, 14, 15, 16, 17, 23, 26, 29):
        D = (S[b] - S[a - 1]) / 30; dx, dy = drift(a, b, D, k); px = lambda d: d * 10.8 * D / 2
        if a in (14, 26): dx *= .6
        up = 70 if a == 14 else 0
        e = list(re.finditer(r", ([\d.]+), ([\d.]+)\}(?=,|\}\})", l)); assert len(e) == 2, (a, len(e))
        for z, g in ((1, e[1]), (-1, e[0])): l = l[:g.start()] + f", {float(g[1]) + z * px(dx):.0f}, {float(g[2]) + z * px(dy) + up:.0f}}}" + l[g.end():]
        q[i] = l; film.append([a, b, S[a - 1], S[b] - 1, st.median([V[c] for c in cl(a, b) if c in V]), [round(dx, 1), dy]])
open(R + "src/Shots10s.luau", "w", encoding="utf-8", newline="\n").write("\n".join(q))
film.append([25, 25, S[24], S[25] - 1, 0, []]) # red card in the hospital
film.sort(key=lambda f: f[4] * 1.0 - (f[3] - f[2]) / 30 * 2); json.dump(film, open(R + "source/film/strong.json", "w"))
print("shots to film", len(film), "pictures", sum(f[3] - f[2] + 1 for f in film)); print(" ".join(f"{f[0]}-{f[1]}:{f[4]}{f[5]}" for f in sorted(film)))