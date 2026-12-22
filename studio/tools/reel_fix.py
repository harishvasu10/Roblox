import json, os, shutil, subprocess, sys, glob
D = r"C:\Users\Admin\Downloads\roblox_studio_sample"; A = r"C:\Users\Admin\Downloads\frames_reel"
if os.path.isdir(A):
    for f in glob.glob(A + r"\*.jpg"): shutil.move(f, D + r"\frames_reel\\" + os.path.basename(f))
    os.rmdir(A)
t = open("reel.py", encoding="utf-8").read(); open("reel.py", "w", encoding="utf-8").write(t.replace('"../frames_reel"], check', '"frames_reel"], check'))
L = json.load(open("../reel.json")); subprocess.run([sys.executable, "reel.py", "28"], check=True); q = json.load(open("../reel.json"))
if len(L) == 6: L = L[:4] + q + L[4:]
json.dump(L, open("../reel.json", "w")); print(L, sum(b - a for a, b in L))
r = subprocess.run([r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe", "-b", "--factory-startup", "--python-exit-code", "1", "-P", "reel_bl.py"], capture_output=True, text=True, errors="replace"); print(r.stdout[-200:], r.stderr[-400:])
from PIL import Image
P = [i for a, b in L for i in (a, b - 1)]; o = Image.new("RGB", (270 * 7, 960))
for k, i in enumerate(P): o.paste(Image.open(f"{D}/frames_reel/{i:04d}.jpg").resize((270, 480)), (k // 2 * 270, k % 2 * 480))
o.save(D + "/light_sample_sheet.jpg", quality=90)
