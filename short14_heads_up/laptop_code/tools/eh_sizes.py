"""Sizes needed for real contact: claw tips for every curl, mouth, bridge arch, end of the slide, basket rim."""
import re, struct, json, numpy as np
R = "SHORT14_FOLDER/"
def rx(a): a = np.radians(a); c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(a): a = np.radians(a); c, s = np.cos(a), np.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
FT, ANK = 1.28, 1.02
def tip(toe, curl): # in the frame of the ankle
    a = {1: 34, 2: 0, 3: -34, 4: 180}[toe]; b = toe == 4; z = (.80 if b else 1.06 if toe == 2 else 1) * FT
    M = ry(a); p = M @ np.array([0, -.34 * FT, -(.55 if b else .72) * FT]); M = M @ rx(6 - curl * 38); p = p + M @ np.array([0, 0, -1.02 * z]); M = M @ rx(-8 - curl * 46); p = p + M @ np.array([0, -.02 * z, -.14 * z]); M = M @ rx(9 - curl * 22); return p + M @ np.array([0, -.44 * z, -2.12 * z])
for c in (0, .3, .6, .8, 1, 1.2, 1.4, 1.6): print("curl", c, {t: tip(t, c).round(2).tolist() for t in (1, 2, 3, 4)}, "1-3", round(float(np.linalg.norm(tip(1, c) - tip(3, c))), 2), "2-4", round(float(np.linalg.norm(tip(2, c) - tip(4, c))), 2))
t = open(R + "src/EHManifest.luau", encoding="utf-8").read(); print(re.findall(r"_(?:d0|mw|mh)\s*=\s*[^,}]+", t), re.findall(r"_box\s*=\s*\{.{0,300}", t))
def mesh(f):
    b = open(R + "assets/bubbleboy/" + f, "rb").read(); i = b.index(b"\n") + 1; v = b[:i]; h = struct.unpack_from("<HBB", b, i); nv = struct.unpack_from("<I", b, i + h[0] - 8)[0]; return v, h, nv, b, i
P = json.load(open(R + "src/eh_props.json"));
for n in ("bridge", "basket", "basketB", "basketC", "slide", "bench", "egg0", "birdbath", "shellA"): print(n, P.get(n) or P.get("E_" + n))
src = open(R + "tools/eh_props.py", encoding="utf-8").read()
for w in ('"bridge"', '"slide"', '"baskets"', '"lamb'): i = src.find("want(" + w); print("=====", w, src[i:i + 1700])
