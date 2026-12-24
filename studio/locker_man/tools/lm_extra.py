"""Dial faces, window pictures, gym meshes and the hero's new hair. python lm_extra.py <version>  (Blender's python; pictures with letters are made by lm_pics.py)"""
import sys, re, numpy as np
from lm_lib import *
VER = sys.argv[1]
def quad(name, w, h, tile, mat):   # lies flat, faces up, uv in tiles
    m = Mesh(); a, b = np.meshgrid(np.linspace(-w / 2, w / 2, 9), np.linspace(-h / 2, h / 2, 9)); P = np.c_[a.ravel(), 0 * a.ravel(), b.ravel()]; m.add(P, np.tile([0, 1., 0], (81, 1)), np.c_[P[:, 0], P[:, 2]] / tile, grid(9, 9)); m.save(name, mat)
    # a flat mesh has no height: two hidden corner triangles give it a little
quad(f"hall{VER}_floor", 60, 72, 5, "floor"); quad(f"hall{VER}_side", 72, 28, 9, "plaster"); quad(f"hall{VER}_back", 60, 28, 9, "plaster")
# hero hair: same shape as before, as a new mesh so that the streaks can shine by themselves
s = open(os.path.join(OUT, "hair_hero.mesh"), "rb").read().decode("ascii", "ignore"); q = s.split("\n", 2); v = np.array(re.findall(r"\[([^\]]+)\]", q[2])); v = np.array([list(map(float, x.split(","))) for x in v]).reshape(-1, 3, 3)
P, N, U = v[:, 0] * (.5 if q[0].strip().endswith("1.00") else 1), nrm(v[:, 1]), v[:, 2, :2]; U = np.c_[U[:, 0], 1 - U[:, 1]]
m = Mesh(); m.add(P, N, U, np.arange(len(P)).reshape(-1, 3)); m.save(f"hair{VER}_hero", "hair")
json.dump({k: q for k, q in MAN.items()}, open("../src/extra_manifest.json", "w")); print(MAN)
