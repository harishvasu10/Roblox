"""python eh_build.py sam_mesh.py a body : look/sam_meshes.npz -> one .mesh file each, with tangents, in Studio's folder and in assets/bubbleboy. Only plain number arrays are accepted."""
import sys, os, glob, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, lm_lib, re
lm_lib.OUT = max(glob.glob(os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "*", "content", "bubbleboy")), key=os.path.getmtime); R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
z = {}
for q in ("sam_meshes", "room_meshes"): v = np.load(os.path.join(R, "look", q + ".npz"), allow_pickle=False); z.update({k: v[k] for k in v.files})
N = sorted({k[:-2] for k in z}); off = 0
for n in N:
    assert re.fullmatch(r"[A-Za-z0-9_]+", n), n
    m = lm_lib.Mesh(); u = z[n + "_t"].astype(float).copy(); u[:, 1] = 1 - u[:, 1]; p = z[n + "_p"]; q = z[n + "_n"].astype(float); m.add(p, lm_lib.nrm(q), u, z[n + "_i"].reshape(-1, 3)); m.save(n, "none"); off = max(off, float(abs((p.min(0) + p.max(0)) / 2).max())); shutil.copy2(os.path.join(lm_lib.OUT, n + ".mesh"), os.path.join(R, "assets", "bubbleboy", n + ".mesh"))
print(len(N), "meshes, biggest", max(q["tris"] for q in lm_lib.MAN.values()), "faces, middle off by at most", round(off, 4)); print(N); print("done body")
