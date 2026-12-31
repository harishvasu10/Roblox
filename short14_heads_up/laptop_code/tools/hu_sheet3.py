"""python hu_sheet3.py out_prefix folders first_clip last_clip [clips per sheet] [width] : first, middle, last picture of every clip with lines at 25, 64, 72, 75 % and the clip number.
folders like fr1,rB,r1 : the first folder that holds the picture wins; a picture in 'near' folders may be up to 0 away."""
import sys, os, json
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; FN = ImageFont.truetype("C:/Windows/Fonts/verdanab.ttf", 13)
C = json.load(open(R + "final/heads_up_full_clips.json", encoding="utf8"))
def three(c): a, b = c["startFrame"], c["endFrame"]; return [f + (10000 if f < 91 else 0) for f in (a + 1, (a + b) // 2, b - 2)]
def src(f, fo):
    for d in fo:
        p = R + f"film/{d}/{f:05d}.jpg"
        if os.path.exists(p): return p
if __name__ == "__main__":
    out, fo, a, b = sys.argv[1], sys.argv[2].split(","), int(sys.argv[3]), int(sys.argv[4]); per = int(sys.argv[5]) if len(sys.argv) > 5 else 25; W = int(sys.argv[6]) if len(sys.argv) > 6 else 128
    H = W * 16 // 9; col = 5 if per <= 25 else 6; L = [c for c in C if a <= c["n"] <= b and (not os.environ.get("ONLY") or src(three(c)[1], fo))]
    for s in range(0, len(L), per):
        P = L[s:s + per]; rows = -(-len(P) // col); im = Image.new("RGB", (col * (3 * W + 10), rows * (H + 20)), (20, 20, 20)); d = ImageDraw.Draw(im)
        for i, c in enumerate(P):
            x0, y0 = i % col * (3 * W + 10), i // col * (H + 20); d.text((x0 + 2, y0 + 1), f"{c['n']}  {c['startFrame']}-{c['endFrame'] - 1}  {c['words']}"[:3 * W // 8], font=FN, fill="white")
            for j, f in enumerate(three(c)):
                p = src(f, fo)
                if not p: continue
                q = Image.open(p); q.draft("RGB", (W * 2, H * 2)); im.paste(q.convert("RGB").resize((W, H), Image.LANCZOS), (x0 + j * W, y0 + 18))
                for y, k in ((15, (255, 120, 0)), (25, (255, 255, 0)), (50, (255, 255, 255)), (64, (0, 255, 255)), (72, (0, 255, 255)), (75, (255, 255, 0))): d.line((x0 + j * W, y0 + 18 + H * y // 100, x0 + j * W + W - 1, y0 + 18 + H * y // 100), fill=k)
                d.line((x0 + j * W, y0 + 18, x0 + j * W, y0 + 18 + H), fill=(60, 60, 60)); d.line((x0 + j * W + W // 2, y0 + 18, x0 + j * W + W // 2, y0 + 18 + H), fill=(255, 255, 255))
        n = f"{out}_{P[0]['n']:03d}.jpg"; im.save(n, quality=88); print(n, im.size)


