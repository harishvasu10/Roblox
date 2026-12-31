"""python ml_small.py          list the picture sizes and the memory they take in Studio (4 bytes per pixel)
python ml_small.py make     also write small copies <set>s_c/n/r/m.png: colour and bumps at most MAXC / MAXN wide, shine and metal 32 wide"""
import os, sys, re
from PIL import Image
D = os.environ["LOCALAPPDATA"] + "/Roblox/Versions/version-f5b76192db064e09/content/bubbleboy/"
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "ml_manifest.luau")).read(); rows = re.findall(r'"(\w+)", "(ml\d+)_(\w+)"\}', src); box = [v for m, v, n in rows if n == "box"][0]
sets = sorted({(box if m in ("steel", "brass", "wood") else v) + "_" + m for m, v, n in rows if m != "thread"}); old = new = 0
MAXC = {"stone": 1024, "walnut": 1024, "relic": 1024, "skirt": 1024, "bodice": 1024, "face": 1024, "cap": 512, "sleeve": 512, "skinA": 512, "skinB": 1024, "key": 512, "dancer": 256, "brass": 256, "steel": 128, "wood": 512}; MAXN = {"stone": 1024, "walnut": 1024, "relic": 512, "skirt": 1024, "bodice": 1024, "face": 512, "skinB": 512, "wood": 512}
for s in sets:
    m = s.split("_")[1]; line = []
    for k in "cnrm":
        im = Image.open(D + f"{s}_{k}.png").convert("RGB"); w, h = im.size; old += w * h * 4; W = min(w, MAXC.get(m, 512) if k == "c" else MAXN.get(m, 256) if k == "n" else 32); H = max(1, round(h * W / w)); new += W * H * 4; line.append(f"{k} {w}x{h}>{W}x{H}")
        if "make" in sys.argv: im.resize((W, H), Image.LANCZOS).save(D + f"{s}s_{k}.png")
    print(s, line)
print("MB before", round(old / 1e6, 1), "after", round(new / 1e6, 1))
