"""<blender python> eh_flick.py folder first last [places] : looks for flicker like kit/flicker_check.py, straight from the filmed pictures, without OpenCV.
Every picture is compared with both neighbours of the same clip; movement is taken out by trying every shift up to 7 points (at 216x384) for every spot. What is in one picture and in neither neighbour is left over.
-> look/flick_1.jpg ... : the strongest places, three pictures side by side (before, this, after). LOOK at them. Also every picture that is the same as the one before."""
import sys, os, json, time
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"; W, H = 216, 384; SH = 7
def load(D, i): im = Image.open(D + f"{i:05d}.jpg"); im.draft("L", (540, 960)); return np.asarray(im.convert("L").resize((W, H), Image.BOX), np.float32)
ORD = sorted(((dy, dx) for dy in range(-SH, SH + 1) for dx in range(-SH, SH + 1)), key=lambda q: q[0] ** 2 + q[1] ** 2)
def box(a, k=9):
    p = np.pad(a, k // 2 + 1, mode="edge")[:-1, :-1].cumsum(0).cumsum(1); return (p[k:, k:] - p[:-k, k:] - p[k:, :-k] + p[:-k, :-k])[:H, :W] / k / k
def rest(a, b):
    q = np.pad(b, SH, mode="edge"); m = np.full((H, W), 999., np.float32)
    # nearest shifts first; nothing over 7 left = no flicker possible in this picture, the other shifts can only make it smaller
    for k, (dy, dx) in enumerate(ORD):
        np.minimum(m, box(np.abs(a - q[SH + dy:SH + dy + H, SH + dx:SH + dx + W])), m)
        if k % 6 == 0 and m.max() <= 7: break
    return m
def job(j):
    D, a, b = j; o = []; p = [load(D, i) for i in range(a, b)]
    for i in range(1, len(p) - 1):
        r1 = rest(p[i], p[i - 1])
        r = np.minimum(r1, rest(p[i], p[i + 1])) if r1.max() > 7 else r1; y, x = np.unravel_index(r.argmax(), r.shape); o.append((a + i, float(r.max()), int(x), int(y), float(np.abs(p[i] - p[i - 1]).mean())))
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
