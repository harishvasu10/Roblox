"""heaped clouds of many puffs, white tops, grey-blue undersides, soft edges: 5 pictures 1024x512 with see-through ground -> source + the folders given. Blender's python. Only the box round each puff is worked on, so it takes seconds."""
import numpy as np, sys, time
from PIL import Image
R = r"SHORT14_FOLDER" + "\\"; OUT = [R + "source\\"] + [a.rstrip("\\/") + "\\" for a in sys.argv[1:]]; W, H = 1024, 512; T0 = time.time()
def noise(rng, oct=6):
    a = np.zeros((H, W), np.float32); s = 0
    for o in range(oct):
        n = 2 ** (o + 2); g = rng.random((n // 2 + 2, n + 2)).astype(np.float32); a += np.asarray(Image.fromarray(g).resize((W, H), Image.BICUBIC)) * .55 ** o; s += .55 ** o
    return a / s
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); sh = Image.new("RGB", (1024, 768), (70, 150, 230))
for k in range(5):
    rng = np.random.default_rng(40 + k); wx, wy, tx = (noise(rng) - .5) * 90, (noise(rng) - .5) * 90, noise(rng, 7) - .5
    col = np.zeros((H, W, 3), np.float32); al = np.zeros((H, W), np.float32); base = 400 - 8 * k; P = []; tops = [(rng.uniform(.2, .8), rng.uniform(.55, 1)) for _ in range(3 + k % 3)]
    for i in range(230):
        x = float(np.clip(rng.normal(.5, .20), .10, .90)); h = max(max(q[1] * np.exp(-((x - q[0]) / .13) ** 2) for q in tops), .16) * (1 - (2 * x - 1) ** 4)
        v = rng.random() ** .8; y = base - 300 * h * v; r = min((22 + 62 * h * (1 - .45 * v)) * rng.uniform(.7, 1.2), y - 14, W * x - 20, W * (1 - x) - 20)
        if r > 12: P.append((x * W, y, r))
    for cx, cy, r in sorted(P, key=lambda q: q[1] + q[2] * .3): # from the top (far) to the bottom (near)
        m0 = int(r * 1.7 + 4); s = (slice(max(0, int(cy) - m0), min(H, int(cy) + m0)), slice(max(0, int(cx) - m0), min(W, int(cx) + m0)))
        X, Y = xx[s] - cx + wx[s] * r / 90, yy[s] - cy + wy[s] * r / 90; d = np.sqrt(X * X + Y * Y) / r; m = np.clip((1.05 - d) / .34, 0, 1); m = m * m * (3 - 2 * m)
        li = .56 + .42 * (-Y / r) + .20 * (X / r) + .16 * np.sqrt(np.clip(1 - d * d, 0, 1)) + tx[s] * .35; hi = np.clip((base - cy + 20) / 290, 0, 1); li = np.clip(np.clip(li, 0, 1) * (.62 + .46 * hi) + .10, 0, 1)
        c = np.stack([150 + 100 * li, 168 + 82 * li, 200 + 50 * li], -1); m3 = m[..., None]; col[s] = col[s] * (1 - m3) + c * m3; al[s] += (1 - al[s]) * m
    c = col / np.maximum(al[..., None], .02); low = np.clip((base + 34 + wy * .4 - yy) / 46, 0, 1); al = al * low * low * (3 - 2 * low) * np.clip(.96 + tx * .4, 0, 1) * np.minimum(np.minimum(xx, W - 1 - xx) / 30, np.minimum(yy, H - 1 - yy) / 16).clip(0, 1)
    im = Image.fromarray(np.dstack([np.clip(np.where(al[..., None] > .004, c, 225), 0, 250), al * 255]).astype(np.uint8), "RGBA")
    for o in OUT: im.save(o + f"s12_cloud_{k}.png")
    q = im.resize((512, 256)); sh.paste(q, (k % 2 * 512, k // 2 * 256), q)
sh.save(R + "look\\clouds.jpg", quality=85); print("ok", round(time.time() - T0, 1), "s")
