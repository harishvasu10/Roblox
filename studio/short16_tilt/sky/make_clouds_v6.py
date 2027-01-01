"""Skies v6 (joined groups of clouds). Skies v5 (clouds down to under the horizon, because our cameras look flat or down). Skies v2: separate, uneven cumulus clouds all over the sky, no row, no straight base (owner 31 Dec 02:15 IST; SensBlox 'Water And Fire' sky).
python make_clouds_v2.py OUT_DIR SIZE day|morning|sunset [SEED]   -> six skybox faces. Same clouds in every time of day."""
import numpy as np, sys, math
from numba import njit, prange
from PIL import Image
OUT, N, LOOK = sys.argv[1], int(sys.argv[2]), sys.argv[3]
SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 5
rng = np.random.default_rng(SEED); M = 64; R = rng.random((M, M, M)).astype(np.float32)
# round puffs like a cauliflower: distance to scattered points, three sizes, repeats without a seam (1 = middle of a puff)
from scipy.spatial import cKDTree
Q = 128; g = (np.stack(np.meshgrid(*[np.arange(Q)]*3, indexing="ij"), -1).reshape(-1, 3)+.5)/Q; B = np.zeros(Q**3)
for cnt, w in ((5, .60), (11, .27), (23, .13)):
    ce = np.stack(np.meshgrid(*[np.arange(cnt)]*3, indexing="ij"), -1).reshape(-1, 3); pt = ((ce+rng.random(ce.shape))/cnt) % 1.
    B += w*np.clip(1-cKDTree(pt, boxsize=1.).query(g, workers=-1)[0]*cnt*1.05, 0, 1)
B = B.reshape(Q, Q, Q).astype(np.float32)
# --- places: scattered directions, no two alike in height next to each other
cl = []   # dir, angular radius, wide, tall
def put(lo, hi, r0, r1, want, gap):
    k = 0
    for _ in range(6000):
        if k >= want: break
        e = math.asin(rng.uniform(math.sin(math.radians(lo)), math.sin(math.radians(hi)))); a = rng.uniform(0, 2*math.pi)
        d = np.array([math.cos(e)*math.cos(a), math.sin(e), math.cos(e)*math.sin(a)]); r = math.radians(rng.uniform(r0, r1))
        ok = True
        for c in cl:
            an = math.acos(max(-1, min(1, float(d@c[0]))))
            if an < (r+c[1])*gap: ok = False; break
            da = abs((math.atan2(d[2], d[0])-math.atan2(c[0][2], c[0][0])+math.pi) % (2*math.pi)-math.pi)
            if da < math.radians(24) and abs(math.asin(d[1])-math.asin(c[0][1])) < math.radians(5) and an < 1.2: ok = False; break   # never two side by side at one height
        if ok: cl.append((d, r)); k += 1
put(3, 13, 6, 9, 9, .86); put(-15, 1, 5, 8, 11, .9); put(16, 40, 13, 18, 7, .86); put(42, 80, 11, 17, 6, .95); put(5, 34, 4, 9, 22, .92); put(30, 85, 5, 9, 14, .95); put(-16, 22, 2, 4.2, 34, .95); put(-13, 4, 6, 9, 9, .8); put(-26, -8, 4, 7, 12, .88)
# v6: many clouds are joined to one to three neighbours, so they grow into bigger uneven groups (owner 31 Dec 07:05: "two clouds can be attached, that looks realistic"); some stay alone
base = list(cl)
for c in base:
    if c[1] < math.radians(3.4) or rng.random() > .72: continue
    side = rng.choice([-1, 1]); par = c
    for j in range(rng.integers(1, 4)):
        d0 = par[0]; rt = np.cross(d0, [0, 1, 0]); rt /= np.linalg.norm(rt); up = np.cross(rt, d0); r = c[1]*rng.uniform(.55, .95)
        an = (par[1]+r)*rng.uniform(.50, .66); t = math.radians(rng.uniform(8, 48))*rng.choice([-1, 1]); d = d0*math.cos(an)+(rt*side*math.cos(t)+up*math.sin(t))*math.sin(an); d /= np.linalg.norm(d)
        if d[1] > .97: break
        cl.append((d, r)); 
        if rng.random() < .5: par = (d, r)
        else: side = -side
K = len(cl); P = 16
CD = np.array([c[0] for c in cl]); CR = np.array([c[1] for c in cl]); PF = np.zeros((K, P, 4)); AX = np.zeros((K, 3, 3))
for i in range(K):
    f = CD[i]; rt = np.cross(f, [0, 1, 0]); rt /= np.linalg.norm(rt); AX[i, 0] = rt; AX[i, 1] = np.cross(rt, f); AX[i, 2] = f
    lean = rng.uniform(-.28, .28); peak = rng.uniform(-.35, .35); tall = rng.uniform(.45, .85)
    for p in range(P):
        x = rng.uniform(-.68, .68); h = max(.0, 1-((x-peak)/.8)**2)*tall
        y = -.18+lean*x*.6+rng.uniform(0, 1)*h*.75; rr = rng.uniform(.16, .34)*(1-.45*abs(x)) if p > 3 else rng.uniform(.28, .38)
        if p <= 3: x *= .6; y = -.10+lean*x+rng.uniform(0, .25)
        PF[i, p] = (x, y, rng.uniform(-.25, .25), rr)
@njit(fastmath=True)
def vn(R, x, y, z):
    M = 64; x += 640.; y += 640.; z += 640.; i = int(x); j = int(y); k = int(z); f = x-i; g = y-j; h = z-k
    f = f*f*(3-2*f); g = g*g*(3-2*g); h = h*h*(3-2*h); a = i % M; b = j % M; c = k % M; A = (a+1) % M; B = (b+1) % M; C = (c+1) % M
    return ((R[a,b,c]*(1-f)+R[A,b,c]*f)*(1-g)+(R[a,B,c]*(1-f)+R[A,B,c]*f)*g)*(1-h)+((R[a,b,C]*(1-f)+R[A,b,C]*f)*(1-g)+(R[a,B,C]*(1-f)+R[A,B,C]*f)*g)*h
@njit(fastmath=True)
def puff(B, x, y, z):   # turned, so no grid lines show; smooth between the points
    M = 128; X = (.66*x+.48*y-.58*z+20)*M; Y = (-.30*x+.88*y+.38*z+20)*M; Z = (.69*x-.07*y+.72*z+20)*M
    i = int(X); j = int(Y); k = int(Z); f = X-i; g = Y-j; h = Z-k; a = i % M; b = j % M; c = k % M; A = (a+1) % M; D = (b+1) % M; C = (c+1) % M
    return ((B[a,b,c]*(1-f)+B[A,b,c]*f)*(1-g)+(B[a,D,c]*(1-f)+B[A,D,c]*f)*g)*(1-h)+((B[a,b,C]*(1-f)+B[A,b,C]*f)*(1-g)+(B[a,D,C]*(1-f)+B[A,D,C]*f)*g)*h
@njit(fastmath=True)
def dens(R, pf, s, x, y, z, det, oc):
    b = -9.
    for p in range(pf.shape[0]):
        q = pf[p]; d = 1-math.sqrt((x-q[0])**2+(y-q[1])**2+(z-q[2])**2)/q[3]
        k = max(0., .35-abs(b-d))/.35; b = max(b, d)+k*k*.09
    if b < -.8: return 0.
    n = puff(R, x*.34*det+s*.137, y*.34*det+s*.271, z*.34*det+s*.419)
    if oc > 2: n = n*.74+.26*puff(R, x*1.15*det+s*.31, y*1.15*det, z*1.15*det+.4)
    e = b*.80+(n-.42)*2.0
    lo = (y+.36+(n-.4)*.5)/.30                # soft, uneven underside
    return max(0., min(1., e*2.4))*max(0., min(1., lo))
@njit(parallel=True, fastmath=True)
def march(B, R, D, CD, CR, AX, PF, S):
    H, W, _ = D.shape; K = CD.shape[0]; O = np.zeros((H, W, 3), np.float32)
    for j in prange(H):
        for i in range(W):
            r = D[j, i]; T = 1.; L = 0.; far = 0.; jit = vn(R, i*.91+.3, j*.87+.2, 1.5)
            for c in range(K):
                co = r[0]*CD[c,0]+r[1]*CD[c,1]+r[2]*CD[c,2]
                if co < math.cos(CR[c]*1.25): continue
                sz = math.tan(CR[c]); ax = AX[c]
                x = (r[0]*ax[0,0]+r[1]*ax[0,1]+r[2]*ax[0,2])/co/sz; y = (r[0]*ax[1,0]+r[1]*ax[1,1]+r[2]*ax[1,2])/co/sz
                s0 = S[0]*ax[0,0]+S[1]*ax[0,1]+S[2]*ax[0,2]; s1 = S[0]*ax[1,0]+S[1]*ax[1,1]+S[2]*ax[1,2]; s2 = S[0]*ax[2,0]+S[1]*ax[2,1]+S[2]*ax[2,2]
                s2 = min(s2, .25)-.15; q = math.sqrt(s0*s0+s1*s1+s2*s2); s0 /= q; s1 /= q; s2 /= q
                det = .75+CR[c]*1.6; n = 44; dt = 1.3/n; fz = max(0., min(1., (.16-CR[c])/.13))
                for t in range(n):
                    z = -.65+(t+jit)*dt; d = dens(B, PF[c], float(c), x, y, z, det, 5)
                    if d <= .003: continue
                    sh = 0.
                    for g in range(1, 6):
                        u = .055*g*(1+.18*g); sh += dens(B, PF[c], float(c), x+s0*u, y+s1*u, z+s2*u, det, 4 if g < 3 else 2)*.055*(1+.36*g)
                    lum = .74*(math.exp(-sh*9)*.8+math.exp(-sh*2.2)*.2)+.34*max(0., min(1., .35+(y+.3)*.9))
                    a = 1-math.exp(-d*dt*26); L += T*a*lum; far += T*a*fz; T *= 1-a
                    if T < .01: break
                if T < .01: break
            A = 1-T; O[j, i, 0] = L/A if A > 1e-4 else 0; O[j, i, 1] = A; O[j, i, 2] = far/A if A > 1e-4 else 0
    return O
LK = {"day": dict(sun=(.62, .60, -.50), top=(70, 128, 204), mid=(126, 176, 228), hor=(206, 224, 236), lit=(255, 250, 242), dark=(158, 166, 194)),
      "morning": dict(sun=(.80, .40, -.45), top=(98, 146, 208), mid=(160, 190, 222), hor=(252, 222, 196), lit=(255, 241, 224), dark=(152, 150, 180)),
      "sunset": dict(sun=(-.84, .30, .45), top=(58, 78, 152), mid=(140, 134, 186), hor=(255, 196, 128), lit=(255, 216, 170), dark=(136, 100, 134))}[LOOK]
C = {k: np.array(v, float) for k, v in LK.items()}; S = C["sun"]/np.linalg.norm(C["sun"])
def ray(f, u, v):
    o = np.ones_like(u); return np.stack({"Ft": (u, -v, -o), "Bk": (-u, -v, o), "Lf": (-o, -v, -u), "Rt": (o, -v, u), "Up": (u, o, v), "Dn": (u, -o, -v)}[f], -1)
def ss(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
u, v = np.meshgrid((np.arange(N)+.5)/N*2-1, (np.arange(N)+.5)/N*2-1)
def paint(D):
    D = D/np.linalg.norm(D, axis=-1, keepdims=True); e = np.degrees(np.arcsin(D[..., 1]))
    c = C["hor"]+(C["mid"]-C["hor"])*(ss(-34, -8, e) if LOOK == "morning" else ss(-16, 9, e))[..., None]; c = c+(C["top"]-c)*ss(3, 70, e)[..., None]
    O = march(B, R, D.astype(np.float64), CD, CR, AX, PF, S); l = np.clip((O[..., 0]-.12)/.62, 0, 1)[..., None]
    k = C["dark"]+(C["lit"]-C["dark"])*l**.85; k = k+(C["hor"]*.5+C["mid"]*.5-k)*(O[..., 2]*.45)[..., None]
    c = c+(k-c)*(O[..., 1]*ss(-30, -24, e))[..., None]
    return np.clip(c+(np.random.default_rng(1).random(c.shape[:2]+(1,))-.5)*1.4, 0, 255).astype(np.uint8)
if N > 0:
    for f in ("Ft", "Bk", "Lf", "Rt", "Up", "Dn"): Image.fromarray(paint(ray(f, u, v))).save(f"{OUT}/{LOOK}_{f}.png")
# phone views (9:16, as our camera sees it), eye level a bit up, four sides
def view(az, el, w=540, h=960, fov=70):
    t = math.tan(math.radians(fov/2)); x, y = np.meshgrid((np.arange(w)+.5)/w*2-1, 1-(np.arange(h)+.5)/h*2); x = x*t*w/h; y = y*t
    a, e = math.radians(az), math.radians(el); cy = y*math.cos(e)+math.sin(e); cz = math.cos(e)-y*math.sin(e)
    return np.stack((x*math.cos(a)+cz*math.sin(a), cy, x*math.sin(a)-cz*math.cos(a)), -1)
W = Image.new("RGB", (4*550-10, 960), (15, 15, 15)); [W.paste(Image.fromarray(paint(view(a, 28))), (i*550, 0)) for i, a in enumerate((0, 90, 180, 270))]; W.save(f"{OUT}/{LOOK}_phone_views.jpg", quality=92)
