"""Makes a new version of Inkjaw and takes test pictures: python s10_make.py g tex,head,body whole,face,shut
paint first, then head and body at the same time, then small bump pictures, then the pictures in Studio, last the comparison with the master picture"""
import subprocess, sys, os, time
B = r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"; H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); v, w, st = sys.argv[1:4]; w = w.split(","); t = time.time()
def go(x): return subprocess.Popen([B, "-b", "--factory-startup", "--python-exit-code", "1", "-P", H + r"\s10_dragon.py", "--", v, x], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
def end(L):
    for p in L:
        o = p.communicate(timeout=200)[0]
        if p.returncode: print(o[-2500:]); raise SystemExit("STOPPED")
if "tex" in w: end([go("tex")])
for x in w:
    if x != "tex": end([go(x)])
if w != ["none"]: subprocess.run([sys.executable, "s10_slim.py"], cwd=H, check=True)
print("made", round(time.time() - t), "s", flush=True); o = subprocess.run([sys.executable, "s10_still.py", st], cwd=H, capture_output=True, text=True, encoding="utf-8", errors="replace"); print("\n".join(l for l in (o.stdout + o.stderr).splitlines() if "HTTP 403" not in l)[-1800:])
if "master" in st:
    from PIL import Image
    a = Image.open(R + r"\source\head_1_book_jaws.png").convert("RGB"); b = Image.open(R + r"\pictures_test\master.jpg").convert("RGB").crop((0, 150, 1080, 1770)); s = Image.new("RGB", (2160, 1620)); s.paste(a.resize((1080, 1620), Image.LANCZOS), (0, 0)); s.paste(b, (1080, 0)); s.save(R + r"\pictures_test\side_by_side.jpg", quality=92)
print("total", round(time.time() - t), "s")
