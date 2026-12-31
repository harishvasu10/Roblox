"""python eh_jump2.py [degrees] [studs] : reads look/jump/*.json from eh_jump.py and lists the jumps per shot"""
import json, glob, math, sys, re
R = "SHORT14_FOLDER/"; D = {}
for f in glob.glob(R + "look/jump/*.json"): D.update({int(k): v for k, v in json.load(open(f)).items()})
GA, GS = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6, float(sys.argv[2]) if len(sys.argv) > 2 else .8
T = open(R + "PROGRESS.md", encoding="utf-8").read(); ST = [0, 83, 123, 184, 279, 322, 357, 425, 477, 565, 653, 718, 830, 870, 914, 990]
CL = "33:1039 36:1133 39:1210 41:1257 43:1350 45:1399 46:1428 48:1496 50:1541 51:1585 53:1647 54:1673 56:1767 57:1814 60:1922 62:1995 64:2045 66:2132 68:2174 70:2241 72:2297 73:2328 75:2438 77:2523 78:2564 79:2598 81:2668 82:2714 84:2801 86:2872 87:2899 88:2923 89:2946 90:2972 92:3054 94:3137 96:3201 98:3255 100:3324 102:3390 104:3439 105:3486 107:3550 108:3582 110:3649 112:3739 113:3756 115:3802 117:3893 119:3969 121:4027 123:4087 125:4160 127:4214 129:4274 131:4348 132:4404 133:4483 135:4549 136:4586 138:4645 140:4756 141:4815 143:4891"
ST += [int(q.split(":")[1]) for q in CL.split()]; assert len(ST) == 80, len(ST)
def ang(u, v): return math.degrees(2 * math.asin(min(1, math.dist(u, v) / 2)))
def dist(u, v): return math.dist(u, v)
n = 0
for k, a in enumerate(ST):
    b = ST[k + 1] if k < 79 else 4924; S = {}
    for f in range(a + 1, b):
        if f not in D or f - 1 not in D: continue
        (c, h), (c0, h0) = D[f], D[f - 1]; S.setdefault("camera turn", {})[f] = ang(c[:3], c0[:3]); S.setdefault("camera move", {})[f] = dist(c[3:6], c0[3:6])
        for w in h:
            if w in h0: S.setdefault(w, {})[f] = dist(h[w], h0[w])
    out = []
    for w, q in S.items():
        g = GA if w == "camera turn" else GS
        for f, v in q.items():
            near = max(q.get(f - 1, 0), q.get(f + 1, 0));
            if v > g and v > 2.6 * near + .05: out.append(f"{w} {f} ({v:.1f}, beside {near:.1f})")
    if out: n += len(out); print(f"shot {k + 1}:", "; ".join(out))
print("jumps:", n, "pictures read:", len(D))
