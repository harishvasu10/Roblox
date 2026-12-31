"""python k_white.py 0-1800 [step]: share of the picture that is burnt out (all three colours over 250) in frames_k, worst first, grouped by clip"""
import sys, os, json
from PIL import Image, ImageChops
R = "SHORT14_FOLDER/"; a, b = map(int, sys.argv[1].split("-")); st = int(sys.argv[2]) if len(sys.argv) > 2 else 6
S = [c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))] + [4993]; W = {}
for f in range(a, b, st):
    p = f"{R}frames_k/{f:04d}.jpg"
    if not os.path.exists(p): continue
    im = Image.open(p); im.draft("RGB", (450, 800)); r, g, bl = im.convert("RGB").resize((225, 400), Image.BOX).split(); m = ImageChops.darker(ImageChops.darker(r, g), bl).histogram(); c = max(k for k in range(184) if S[k] <= f) + 1; v = 100 * sum(m[250:]) / 90000
    if v > W.get(c, (0,))[0]: W[c] = (v, f)
for c, (v, f) in sorted(W.items(), key=lambda q: -q[1][0])[:30]: print(f"clip {c}: {v:.1f} % at {f}")
