"""python k_test.py name 1536,1561,... : single test pictures in full size -> look/<name>/NNNN.jpg and a sheet look/<name>.jpg"""
import os, sys, subprocess
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"; n, L = sys.argv[1], [int(x) for x in sys.argv[2].split(",")]; os.makedirs(R + "look/" + n, exist_ok=True)
subprocess.run([sys.executable, "studio_view.py", "record"], capture_output=True); env = dict(os.environ, LOOK="1", HOLD=".2", VIEW="", V2="1", Q="85", PYTHONIOENCODING="utf-8")
p = subprocess.run([sys.executable, "-u", "s10_rec.py", "list", sys.argv[2], "look/" + n], capture_output=True, text=True, encoding="utf-8", errors="replace", env=env); o = p.stdout + p.stderr; print("\n".join(l[:300] for l in o.splitlines() if any(w in l for w in ("found", "rror", "did not", "SAYS", "OFF", "missing", "Look", "T10"))))
s = Image.new("RGB", (8 * 270, (len(L) + 7) // 8 * 480)); r = ImageDraw.Draw(s)
for i, f in enumerate(L):
    q = f"{R}look/{n}/{f:04d}.jpg"
    if os.path.exists(q): im = Image.open(q); im.draft("RGB", (450, 800)); s.paste(im.convert("RGB").resize((268, 476)), (i % 8 * 270, i // 8 * 480)); r.text((i % 8 * 270 + 4, i // 8 * 480 + 3), str(f), fill=(255, 255, 0))
s.save(f"{R}look/{n}.jpg", quality=87)
