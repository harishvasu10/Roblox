"""Finds single pictures in frames_k where a small part jumps (a face that is missing, a letter gone).
system python: python k_odd.py small a b      -> look/odd_a.npyraw (grey 180x320, one byte a point)     run several ranges at once only when Studio does not film
Blender python: python k_odd.py find          -> list, worst first
middle of a clip: a tile differs from the picture before AND after, while these two agree. First / last picture: a tile differs from its neighbour much more than the neighbours differ from each other."""
import sys, os, json
R = "SHORT14_FOLDER/"; D = R + "frames_k/"; O = R + "look/"
if sys.argv[1] == "small":
    from PIL import Image
    a, b = int(sys.argv[2]), int(sys.argv[3])
    with open(O + f"odd_{a}.raw", "wb") as o:
        for f in range(a, b):
            im = Image.open(f"{D}{f:04d}.jpg"); im.draft("L", (450, 800)); o.write(im.convert("L").resize((180, 320), Image.BOX).tobytes())
    print("ok", a, b)
else:
    import numpy as np
    S = [c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))] + [4993]
    L = sorted(int(n[4:-4]) for n in os.listdir(O) if n.startswith("odd_") and n.endswith(".raw"))
    G = np.concatenate([np.frombuffer(open(O + f"odd_{a}.raw", "rb").read(), np.uint8).reshape(-1, 320, 180) for a in L]).astype(np.int16); print(G.shape)
    def tile(x): return np.abs(x).reshape(40, 8, 18, 10).mean((1, 3))
    out = []
    for i in range(184):
        a, b = S[i], S[i + 1]
        if b - a < 4: continue
        d1 = [tile(G[f + 1] - G[f]) for f in range(a, b - 1)]; d2 = [tile(G[f + 2] - G[f]) for f in range(a, b - 2)]
        for f in range(a + 1, b - 1): v = np.minimum(d1[f - a - 1], d1[f - a]) - 1.0 * d2[f - a - 1]; out.append((float(v.max()), f, i + 1, "middle", *map(int, np.unravel_index(v.argmax(), v.shape))))
        near = lambda q: np.max([np.max(np.roll(np.roll(q, x, 1), y, 0) for y in (0,)) if False else np.roll(np.roll(q, x, 1), y, 0) for x in (-1, 0, 1) for y in (-1, 0, 1)], 0)
        v = d1[0] - 1.6 * near(np.maximum(d1[1], d1[2])); out.append((float(v.max()), a, i + 1, "first", *map(int, np.unravel_index(v.argmax(), v.shape))))
        v = d1[-1] - 1.6 * near(np.maximum(d1[-2], d1[-3])); out.append((float(v.max()), b - 1, i + 1, "last", *map(int, np.unravel_index(v.argmax(), v.shape))))
    out.sort(reverse=True)
    for o in out[:60]: print(f"{o[0]:.0f} picture {o[1]} clip {o[2]} {o[3]} at x {o[5] * 60 + 30} y {o[4] * 48 + 24}")
