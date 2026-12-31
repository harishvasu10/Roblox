"""python s12_build.py <version letter> [script.py]   builds pictures (tex) and pieces (body) at the same time with Blender's Python"""
import subprocess, sys, os, time
D = os.path.dirname(os.path.abspath(__file__)); B = "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe"; v = sys.argv[1]; s = sys.argv[2] if len(sys.argv) > 2 else "s12_crook.py"; t = time.time()
P = [(w, subprocess.Popen([B, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.join(D, s), "--", v, w], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", cwd=D)) for w in ("tex", "body")]
for w, p in P: o = p.communicate(timeout=100)[0]; print(w, "exit", p.returncode, "\n".join(o.splitlines()[-12:]))
print(round(time.time() - t), "s")
