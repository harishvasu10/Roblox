"""python hu_stills.py list a b    prints one picture number per clip a..b (at 60 % of the clip; clips 1 to 3 come from opening A)
python hu_stills.py sheet folder out.jpg a b   contact sheet with clip numbers
python hu_stills.py cmp f1 f2 n,n  mean difference of the same picture in two folders"""
import sys, json
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageStat
R = "SHORT14_FOLDER/"; C = json.load(open(R + "kit/heads_up_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]
def pic(k): c = C[k - 1]; f = int(c["startFrame"] + .6 * (c["endFrame"] - c["startFrame"])); return f + (10000 if f < 91 else 0)
def three(k):
    "start, middle and end picture of clip k"
    c = C[k - 1]; a, b = int(c["startFrame"]), int(c["endFrame"]); L = [a, (a + b) // 2, b - 1]; return [f + (10000 if f < 91 else 0) for f in L]
A = sys.argv
if __name__ == "__main__":
    if A[1] == "list": print(",".join(str(pic(k)) for k in range(int(A[2]), int(A[3]) + 1)))
    if A[1] == "list3": print(",".join(str(f) for k in range(int(A[2]), int(A[3]) + 1) for f in three(k)))
    if A[1] == "sheet3":
        # python hu_stills.py sheet3 folder out.jpg a b : three pictures of every clip side by side, three clips in a row
        import os
        a, b = int(A[4]), int(A[5]); n = 3; w, h = 198, 352; N = b - a + 1; g = 12; S = Image.new("RGB", (n * (3 * w + g) - g, -(-N // n) * (h + g) - g), (255, 255, 255)); F = ImageFont.truetype("tahomabd.ttf", 34)
        for i, k in enumerate(range(a, b + 1)):
            for j, f in enumerate(three(k)):
                q = R + f"film/{A[2]}/{f:05d}.jpg"
                im = Image.open(q).resize((w, h), Image.LANCZOS) if os.path.exists(q) else Image.new("RGB", (w, h), (90, 90, 90)); d = ImageDraw.Draw(im)
                if j == 0: d.text((6, 2), str(k), font=F, fill="white", stroke_width=4, stroke_fill="black")
                S.paste(im, (i % n * (3 * w + g) + j * w, i // n * (h + g)))
        S.save(A[3], quality=88); print(S.size)
    if A[1] == "sheet":
        a, b = int(A[4]), int(A[5]); n = 9; w, h = 216, 384; N = b - a + 1; S = Image.new("RGB", (n * w, -(-N // n) * h)); F = ImageFont.truetype("tahomabd.ttf", 30)
        for i, k in enumerate(range(a, b + 1)):
            im = Image.open(R + f"film/{A[2]}/{pic(k):05d}.jpg").resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im); d.text((6, 2), str(k), font=F, fill="white", stroke_width=4, stroke_fill="black"); S.paste(im, (i % n * w, i // n * h))
        S.save(A[3], quality=88); print(S.size)
    if A[1] == "cmp":
        for x in A[4].split(","):
            p = [Image.open(R + f"film/{f}/{int(x):05d}.jpg").convert("L") for f in A[2:4]]; d = ImageChops.difference(*p); h = d.histogram(); print(x, "mean difference %.2f of 255, over 8: %.2f %%" % (ImageStat.Stat(d).mean[0], 100 * sum(h[9:]) / sum(h)))
