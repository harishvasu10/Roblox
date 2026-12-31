"""where the teeth of the mouth are: highest (lower jaw) and lowest (upper jaw) points at the front"""
import struct, glob, os
A = "SHORT14_FOLDER/assets/bubbleboy/"
def verts(f):
    b = open(A + f, "rb").read(); h = b.index(b"\n") + 1; hs, vs, fs = struct.unpack_from("<HBB", b, h); nv, nf = struct.unpack_from("<II", b, h + 4)
    return [struct.unpack_from("<3f", b, h + hs + i * vs) for i in range(nv)]
for f in ("s12_p2_mthL.mesh", "s12_q5_mthU.mesh"):
    V = verts(f); print(f, len(V), [(round(min(v[k] for v in V), 2), round(max(v[k] for v in V), 2)) for k in range(3)])
    up = "mthL" in f
    for z0 in (-9, -8, -7, -6, -5, -4):
        row = []
        for i in range(-8, 8):
            q = [v for v in V if i * .5 <= v[0] < i * .5 + .5 and z0 <= v[2] < z0 + 1]
            row.append(f"{(max if up else min)(v[1] for v in q):5.2f}" if q else "  .  ")
        print("z", z0, " ".join(row))
