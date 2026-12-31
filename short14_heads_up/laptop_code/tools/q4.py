"""light: python q4.py a b : are the filmed pictures a..b whole, 1080x1920, all different? and a small sheet look/q4.jpg"""
import sys, os, hashlib
from PIL import Image
D = "SHORT14_FOLDER/film/review/"; a, b = int(sys.argv[1]), int(sys.argv[2])
seen = {}; bad = []; miss = []; L = []
for i in range(a, b):
    p = D + f"{i:05d}.jpg"
    if not os.path.exists(p): miss.append(i); continue
    d = open(p, "rb").read(); im = Image.open(p)
    if im.size != (1080, 1920) or d[-2:] != b"\xff\xd9": bad.append(i)
    h = hashlib.md5(d).hexdigest()
    if h in seen: bad.append((i, "same as", seen[h]))
    seen[h] = i; L.append(i)
print("there", len(L), "missing", miss[:10], len(miss), "bad", bad)
n = min(12, len(L)); S = Image.new("RGB", (6 * 300, 534 * ((n + 5) // 6)))
for k in range(n):
    im = Image.open(D + f"{L[k * (len(L) - 1) // max(1, n - 1)]:05d}.jpg"); im.draft("RGB", (540, 960)); S.paste(im.convert("RGB").resize((300, 534)), (k % 6 * 300, k // 6 * 534))
S.save("SHORT14_FOLDER/look/q4.jpg", quality=85)
