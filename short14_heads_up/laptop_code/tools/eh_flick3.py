"""<blender python> eh_flick.py folder first last [places] : looks for flicker like kit/flicker_check.py, straight from the filmed pictures, without OpenCV.
Every picture is compared with both neighbours of the same clip; movement is taken out by trying every shift up to 7 points (at 216x384) for every spot. What is in one picture and in neither neighbour is left over.
-> look/flick_1.jpg ... : the strongest places, three pictures side by side (before, this, after). LOOK at them. Also every picture that is the same as the one before."""
import sys, os, json, time
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"; W, H = 216, 384; SH = 7
from PIL import ImageChops, ImageFilter
def load(D, i): im = Image.open(D + f"{i:05d}.jpg"); im.draft("L", (540, 960)); return im.convert("L").resize((W, H), Image.BOX)
ORD = sorted(((dy, dx) for dy in range(-SH, SH + 1) for dx in range(-SH, SH + 1)), key=lambda q: q[0] ** 2 + q[1] ** 2); BL = ImageFilter.BoxBlur(4)
def pad(im): return Image.fromarray(np.pad(np.asarray(im), SH, mode="edge"))
SUB = [q for q in ORD if q[0] % 2 == 0 and q[1] % 2 == 0]; ODD = [q for q in ORD if not (q[0] % 2 == 0 and q[1] % 2 == 0)]; FULL = 40 # over this the picture is calculated with every shift; below it the value is a little too high, never too low
def rest(a, q, L, m=None):
    for k, (dy, dx) in enumerate(L):
        d = ImageChops.difference(a, q.crop((SH + dx, SH + dy, SH + dx + W, SH + dy + H))).filter(BL); m = d if m is None else ImageChops.darker(m, d)
        if k % 6 == 0 and m.getextrema()[1] <= 7: break
    return m
def job(j):
    D, a, b = j; o = []; p = [load(D, i) for i in range(a, b)]; g = [pad(x) for x in p]; n = [np.asarray(x, np.float32) for x in p]
    for i in range(1, len(p) - 1):
        r = rest(p[i], g[i - 1], SUB)
        if r.getextrema()[1] > 7: r = rest(p[i], g[i + 1], SUB, r)
        if r.getextrema()[1] > FULL: r = rest(p[i], g[i - 1], ODD, r)
        if r.getextrema()[1] > FULL: r = rest(p[i], g[i + 1], ODD, r)
        r = np.asarray(r); y, x = np.unravel_index(r.argmax(), r.shape); o.append((a + i, float(r.max()), int(x), int(y), float(np.abs(n[i] - n[i - 1]).mean())))
    return o
if __name__ == "__main__":
    fo, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); n = int(sys.argv[4]) if len(sys.argv) > 4 else 48; D = R + f"film/{fo}/"; t = time.time()
    C = json.load(open(R + "kit/egg_hunt_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; J = []
    for c in C:
        s, e = max(a, c["startFrame"]), min(b, c["endFrame"])
        for k in range(s, e - 2, 20): J.append((D, k, min(e, k + 22)))
    with ProcessPoolExecutor(2) as P: rows = [r for q in P.map(job, J) for r in q]
    rows = {r[0]: r for r in rows}.values(); same = [r[0] for r in rows if r[4] < .02]; print(len(rows), "pictures measured", round(time.time() - t), "s; same as the one before:", same)
    ch = []
    for r in sorted(rows, key=lambda r: -r[1]):
        if any(abs(r[0] - c[0]) < 8 and abs(r[2] - c[2]) + abs(r[3] - c[3]) < 40 for c in ch): continue
        ch.append(r)
        if len(ch) == n: break
    v = [r[1] for r in rows]; print("strength: middle", round(float(np.median(v)), 1), "95 %", round(float(np.percentile(v, 95)), 1), "max", round(max(v), 1)); ch.sort()
    for s in range(0, len(ch), 24):
        pg = Image.new("RGB", (4 * 480, 6 * 210)); d = ImageDraw.Draw(pg)
        for k, (i, st, x, y, _) in enumerate(ch[s:s + 24]):
            px, py = k % 4 * 480, k // 4 * 210; cx, cy = min(max(0, x * 5 - 180), 720), min(max(0, y * 5 - 235), 1450)
            for j in (-1, 0, 1):
                if os.path.exists(D + f"{i + j:05d}.jpg"): pg.paste(Image.open(D + f"{i + j:05d}.jpg").convert("RGB").crop((cx, cy, cx + 360, cy + 470)).resize((156, 204), Image.LANCZOS), (px + (j + 1) * 158, py))
            d.rectangle((px, py, px + 60, py + 12), fill=(0, 0, 0)); d.text((px + 2, py + 1), f"{i} s{st:.0f}", fill=(255, 255, 0))
        pg.save(R + f"look/flick_{s // 24 + 1}.jpg", quality=90)
    print("places", [(r[0], round(r[1])) for r in ch], round(time.time() - t), "s")
