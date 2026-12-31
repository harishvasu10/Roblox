"""flicker result by clip: python v5_flicksort.py -> clips with most blocks, and look/flicks.jpg: for the worst picture of the 14 worst clips the place in n-1, n, n+1"""
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
_a = sys.argv; sys.argv = ["x", "x"]
from s12_look import cut, R
sys.argv = _a
J = json.load(open(R + "look/flick4_0.json")); F = {int(k): v for k, v in J["flick"].items()}; T = []
for c in range(len(cut) - 1):
    q = [(F[n][0], n) for n in range(cut[c], cut[c + 1]) if n in F]
    if q: T.append((sum(x for x, _ in q) / len(q), c + 1, max(q), sum(x >= 3 for x, _ in q), len(q)))
T.sort(reverse=True); print("clip: mean blocks per picture, pictures with 3+, worst picture")
for m, c, w, k, l in T[:45]: print(f"{c}: {m:.1f}  {k}/{l}  {w[1]} ({w[0]})", end=" | ")
L = [c for c in {}]; W = 300; S = Image.new("RGB", (W * 3 * 3, 320 * 5)); f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
pick = [t[2][1] for t in T[:15]]
for i, n in enumerate(pick):
    x, y = F[n][2] * 1800, F[n][3] * 3200; x = min(max(x, 250), 1550); y = min(max(y, 250), 2950)
    for j in range(3):
        im = Image.open(R + f"frames_k2/{n - 1 + j:04d}.jpg").crop((int(x - 250), int(y - 250), int(x + 250), int(y + 250))).resize((W - 4, 316)); ImageDraw.Draw(im).text((4, 2), f"{n - 1 + j} c{next(k for k in range(len(cut)) if cut[k] > n)}", fill=(255, 0, 0), font=f)
        S.paste(im, ((i % 3 * 3 + j) * W, i // 3 * 320))
S.save(R + "look/flicks.jpg", quality=88)
print("\nlight:", [(b[0], b[2]) for b in J["bad"] if b[1] == "light"]); print("others:", [b for b in J["bad"] if b[1] != "light"])
