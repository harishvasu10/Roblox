"""python flick4k_c.py part of : last step of the flicker test. How much of the whole picture changes between i-1 and i+1 (camera nearly still = little). With part = 'sheet': lists the flagged spots of calm pictures and draws them."""
import sys, os, json
from PIL import Image, ImageDraw, ImageChops
R = "SHORT14_FOLDER/"
def path(m):
    b = "%05d.jpg" % (m + (10000 if m < 91 else 0)); p = R + "film/k4fix/" + b; return p if os.path.exists(p) else R + "film/k4/" + b
P = json.load(open(R + "look/flick4kb_1.json")) + json.load(open(R + "look/flick4kb_2600.json"))
if sys.argv[1] != "sheet":
    k, n = int(sys.argv[1]), int(sys.argv[2]); L = sorted(p[1] for p in P if p[0] > 5); L = L[len(L) * k // n:len(L) * (k + 1) // n]; C = {}; M = {}
    def g(m):
        if m not in C:
            for q in [q for q in C if q < m - 2]: del C[q]
            q = Image.open(path(m)); q.draft("L", (270, 480)); C[m] = q.convert("L").resize((270, 480), Image.BOX)
        return C[m]
    for f in L: h = ImageChops.difference(g(f - 1), g(f + 1)).histogram(); M[f] = round(sum(h[7:]) / sum(h) * 100, 1)
    json.dump(M, open(R + f"look/flick4kc_{k}.json", "w"))
else:
    M = {}
    for k in range(int(sys.argv[2])): M.update(json.load(open(R + f"look/flick4kc_{k}.json")))
    lim = float(sys.argv[3]); Q = sorted((p for p in P if p[0] > 5 and M[str(p[1])] < lim), reverse=True); G = []
    for p in Q:
        g = next((g for g in G if abs(g[0][1] - p[1]) <= 25 and abs(g[0][2] - p[2]) < 500 and abs(g[0][3] - p[3]) < 500), None)
        g.append(p) if g else G.append([p])
    print("calm pictures flagged:", len(Q), "of", len(M), "| places:", len(G)); s0 = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    print([(g[0][1], g[0][0], len(g)) for g in G[s0:s0 + 40]]); o = Image.new("RGB", (3160, 1840)); d = ImageDraw.Draw(o)
    for i, g in enumerate(G[s0:s0 + 40]):
        s, f, x, y, n = g[0]
        for j in range(3): q = Image.open(path(f - 1 + j)).convert("RGB"); cx = min(max(x, 260), 1900); cy = min(max(y, 260), 3580); o.paste(q.crop((cx - 260, cy - 260, cx + 260, cy + 260)).resize((206, 206)), ((i % 5) * 632 + j * 208, (i // 5) * 230 + 18))
        d.text(((i % 5) * 632 + 4, (i // 5) * 230 + 3), "%d  %.1f  at %d,%d  x%d  change %.0f%%" % (f, s, x, y, len(g), M[str(f)]), fill="yellow")
    o.save(R + "look/fr/z8.jpg", quality=88)
