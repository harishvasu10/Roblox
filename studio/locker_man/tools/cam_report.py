"""Lists every clip's camera: picture height at start/end, how far the camera travels and turns. Reads src only."""
import re, math, statistics as st, sys
R = r"C:\Users\Admin\Downloads\roblox_studio_locker_man"
num = r"(-?[\d.]+)"
key = r"\{V3\(([^()]*)\),\s*" + num + r",\s*" + num + r",\s*" + num + r"\}"
pat = re.compile(r"cam\(([^{]{1,60}?),\s*" + key + r",\s*" + key + r",\s*\"(\w+)\"(?:,\s*" + num + ")?")
def pos(k, fov):
    try: T = [float(eval(x, {"__builtins__": {}})) for x in k[0].split(",")]
    except Exception: return None
    H, y, p = map(float, k[1:4]); d = H / 2 / math.tan(math.radians(fov / 2)); y, p = math.radians(y), math.radians(p)
    return (T[0] - d * math.sin(y) * math.cos(p), T[1] + d * math.sin(p), T[2] - d * math.cos(y) * math.cos(p)), H, d
rows, odd = [], []
for f in ("Clips1", "Clips2", "Clips3"):
    s = open(rf"{R}\src\{f}.luau", encoding="utf8").read()
    parts = re.split(r"(?m)^C\[(\d+)\]\s*=", s)
    for n, body in zip(parts[1::2], parts[2::2]):
        ms = pat.findall(body)
        if not ms: odd.append(int(n)); continue
        for m in ms:
            fov = float(m[10] or 40); a, b = pos(m[1:5], fov), pos(m[5:9], fov)
            if not a or not b: odd.append(int(n)); continue
            tr = math.dist(a[0], b[0])
            rows.append((int(n), a[1], b[1], fov, tr, tr / ((a[1] + b[1]) / 2), abs(float(m[7]) - float(m[3])), m[9]))
if "-v" in sys.argv:
    for r in rows: print("%3d H %5.1f>%5.1f fov %2.0f travel %5.1f (%.2f pictures) turn %4.1f %s" % r)
H = [min(r[1], r[2]) for r in rows]
print(len(rows), "camera lines; not read:", odd)
for lo, hi in ((0, 8), (8, 12), (12, 18), (18, 26), (26, 99)): print(f"picture height {lo}-{hi} studs:", sum(lo <= h < hi for h in H))
print("median height", st.median(H), "median travel", round(st.median(r[4] for r in rows), 1), "in pictures", round(st.median(r[5] for r in rows), 2), "median turn", st.median(r[6] for r in rows))
print("turn under 12 deg:", sum(r[6] < 12 for r in rows), "travel under a third of a picture:", sum(r[5] < .33 for r in rows))
