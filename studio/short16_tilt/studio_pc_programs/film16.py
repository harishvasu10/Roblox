# Installs the film package: film16.py [files] -> meshes, pictures, skies into castkit\bubbleboy; always writes film_in.luau (all modules in one folder Film16)
from geo16 import *
from PIL import Image
import glob, re, shutil, struct, datetime
R = ROOT; BB = R + r'\castkit\bubbleboy' + '\\'; FI = R + r'\film_in' + '\\'; stamp = datetime.date.today().strftime('%Y%m%d'); log = []
CODE = 'tilt_code_r25'  # folder of the newest code; every version has its own folder, nothing is copied over an older one
def keep(f):  # nothing is overwritten without a dated copy
    if os.path.exists(f): d = R + r'\castkit\old_' + stamp; os.makedirs(d, exist_ok=True); o = d + '\\' + os.path.basename(f); os.path.exists(o) or shutil.copy(f, o)
def put(src, name):
    b = open(src, 'rb').read(); f = BB + name
    if os.path.exists(f) and open(f, 'rb').read() == b: return
    keep(f); open(f, 'wb').write(b); log.append(name)
def mesh(name, p, n, t, i):  # not centred again; v of the package runs up, a mesh file wants it running down
    p = p.astype(float); n = n.astype(float) / 127; n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6); t = t.astype(float).copy(); t[:, 1] = 1 - t[:, 1]; i = i.astype(int).reshape(-1, 3); assert len(i) < 20000 and i.max() < len(p), name; A, w = tangents(p, n, t, i)
    v = np.zeros(len(p), dtype=[('p', '<f4', 3), ('n', '<f4', 3), ('t', '<f4', 2), ('g', 'i1', 4), ('c', 'u1', 4)]); v['p'] = p; v['n'] = n; v['t'] = t; v['g'][:, :3] = np.round(A * 127); v['g'][:, 3] = w * 127; v['c'] = 255
    open(BB + name + '.mesh', 'wb').write(b"version 2.00\n" + struct.pack("<HBBII", 12, 40, 12, len(p), len(i)) + v.tobytes() + i.astype('<u4').tobytes())
def files():
    c = 0
    for f in (FI + r'tilt_meshes\tilt.npz', FI + r'street14\st.npz', FI + r'town\town.npz'):
        z = np.load(f, allow_pickle=False)
        for k in sorted({x[:-2] for x in z.files}): keep(BB + k + '.mesh'); mesh(k, *(z[k + s] for s in ('_p', '_n', '_t', '_i'))); c += 1
    for d in ('tilt_pictures_a', 'tilt_pictures_b'):
        for f in os.listdir(FI + d): f == 's12_q1_flowers.png' or put(FI + d + '\\' + f, f)
    put(FI + r'flowers\s12_q1_flowers.png', 's12_q1_flowers.png'); print(c, 'meshes')
    # evening sky v3: turn Up until it joins on all four sides
    s = R + r'\assets\s' + '\\'; P = {k: Image.open(FI + rf'sunset_v3\sunset_{k}.png').convert('RGB') for k in ('Ft', 'Bk', 'Lf', 'Rt', 'Up', 'Dn')}; a = {k: np.asarray(v, float) for k, v in P.items()}; m = lambda x, y: float(abs(x - y).mean()); best = None
    for q in range(8):
        u = np.rot90(a['Up'][::-1] if q > 3 else a['Up'], q % 4); r = max(m(u[-1], a['Ft'][0]), m(u[0], a['Bk'][0][::-1]), m(u[:, -1], a['Rt'][0][::-1]), m(u[:, 0], a['Lf'][0]))
        if best is None or r < best[0]: best = (r, u, q)
    print('evening Up: turn', best[2], 'difference at the seam', round(best[0], 2)); assert best[0] < 3
    old = R + r'\assets\sky_old2_' + stamp; os.makedirs(old, exist_ok=True)
    for k in P:
        f = s + f'sunset_{k.lower()}.png'; o = old + '\\' + os.path.basename(f); os.path.exists(o) or shutil.copy(f, o)
        if k == 'Up': Image.fromarray(best[1].astype('u1')).save(f)
        else: shutil.copy(FI + rf'sunset_v3\sunset_{k}.png', f)
    for new, w in (('ti_day_', 'day'), ('ti_morning_', 'morning'), ('ti_sunset_', 'sunset'), ('bf5_day_', 'day'), ('bf5_night_', 'night')):
        for F, k in dict(Ft='ft', Bk='bk', Rt='lf', Lf='rt', Up='up', Dn='dn').items(): put(s + f'{w}_{k}.png', new + F + '.png')
    print(len(log), 'pictures new or changed')
def town():
    z = np.load(FI + r'town\town.npz', allow_pickle=False); K = sorted({x[:-2] for x in z.files})
    for k in K: keep(BB + k + '.mesh'); mesh(k, *(z[k + e] for e in ('_p', '_n', '_t', '_i')))
    print(len(K), 'town meshes', sum(len(z[k + '_i']) if z[k + '_i'].ndim > 1 else len(z[k + '_i']) // 3 for k in K), 'triangles')
def modules():
    M = {}
    for f in glob.glob(FI + r'tilt_code\short14_copy\*.txt') + glob.glob(R + r'\castkit\src\*.luau') + glob.glob(FI + CODE + r'\*.txt'): M[os.path.basename(f).split('.')[0]] = open(f, encoding='utf8').read()
    M['Base'] = re.search(r'm\("Base", \[==========\[\n(.*?)\]==========\]\)', open(R + r'\tools\cast_in.luau', encoding='utf8').read(), re.S).group(1)  # our Base with the hair as own mesh
    use = 'TiltFilm TiltRM TiltStage TiltGlide TiltClipsA TiltClipsB TiltClipsC TiltHooks TiltAct TiltCam TiltCast TiltData TiltFrames TiltProps TiltRooms TiltThings TiltExtra Data16X Kit16 Street16 TiltTown TiltTownProps SamCast Street14 StreetProps Base Kit12 People Cast14 HUHair HURoom HWRoom EHProps S12Props S5Props S5Props2'.split()
    # the kit of r24 has our camera changes (600-624, 898-994) already in its table
    def sub(n, a, b, c=1): assert M[n].count(a) == c, (n, a, M[n].count(a)); M[n] = M[n].replace(a, b)
    for n, a, b, c in PATCH: sub(n, a, b, c)
    if '5.3587' in M['TiltProps'] and 'TK_own_blanketU_r1' not in M['TiltProps']:  # repair round 1: the eleven new bed shapes have new file names
        for k in 'TK_own_blanketU TK_own_blanketF TK_own_beltU TK_own_beltU_b TK_own_beltF TK_own_beltF_b TK_own_beltO TK_own_beltO_b TG_own_blanketU TG_own_beltU TG_own_beltU_b'.split(): sub('TiltProps', ', "%s"}' % k, ', "%s_r1"}' % k)
    for n in ('Kit16', 'Street16'): M[n] = 'return require(game.ReplicatedStorage.Tilt16Run.%s) -- the same one the street uses\n' % n
    assert not [n for n in use if n not in M], [n for n in use if n not in M]
    o = ['local R = game.ReplicatedStorage local f = R:FindFirstChild("Film16") or Instance.new("Folder") f.Name = "Film16" f.Parent = R local function m(n, s) local o = f:FindFirstChild(n) or Instance.new("ModuleScript") o.Name = n o.Source = s o.Parent = f end']
    old = R + r'\safety\film_modules_' + datetime.datetime.now().strftime('%m%d_%H%M%S'); shutil.copytree(R + r'\tools\film', old) if os.path.exists(R + r'\tools\film') else None  # the generated modules before this run stay as a copy
    os.makedirs(R + r'\tools\film', exist_ok=True)
    for n in use: s = M[n]; assert ']==========]' not in s; o.append('m("%s", [==========[\n%s]==========])' % (n, s)); open(R + r'\tools\film' + '\\' + n + '.luau', 'w', encoding='utf8', newline='\n').write(s)
    o.append('return #f:GetChildren() .. " film modules in"'); t = '\n'.join(o); open(R + r'\tools\film_in.luau', 'w', encoding='utf8', newline='\n').write(t); print(len(use), 'modules', len(t), 'letters')
TURN = {900: 0, 914: -1.2, 926: -3.0, 938: -4.4, 950: -5.4, 956: -4.4, 962: -1.6, 968: 2.0, 972: 3.4, 978: 2.2, 988: 0}  # extra yaw (minus = to the right): the boy in teal and the four people stay whole in 908-976
def glideturn(t):
    import numpy as np
    t = t.replace('return {\n', 'return {\n' + open(R + r'\tools\glide_898_948.txt').read(), 1); assert '[898]' in t  # clip 26-27 had its camera in the clip itself: the same path as table rows, so it can be turned
    k = np.arange(880, 1010); y = np.interp(k, list(TURN), list(TURN.values())); w = np.exp(-np.arange(-8, 9) ** 2 / (2 * 2.5 ** 2)); y = np.convolve(np.pad(y, 8), w / w.sum(), 'valid'); Y = {int(a): float(b) for a, b in zip(k, y)}
    def one(m):
        v = m[2].split(',')
        if abs(Y.get(int(m[1]), 0)) > .0005: v[3] = '%.3f' % (float(v[3]) + Y[int(m[1])])
        return '[%s]={%s}' % (m[1], ','.join(v))
    return re.sub(r'\[(\d+)\]=\{([^}]*)\}', one, t)
BUMPS = [(612, 13, -7.0, 0.0, 0.0)]  # (middle picture, pictures to each side, x, y, z in road studs): the camera curves around somebody who stands on its way. 612 = the Mayor on the branch
def glidebump(t):
    import math
    def one(m):
        k = int(m[1]); v = m[2].split(',')
        for c, n, x, y, z in BUMPS:
            if abs(k - c) < n: w = math.cos(math.pi / 2 * (k - c) / n) ** 2; v[:3] = ['%.3f' % (float(p) + w * d) for p, d in zip(v[:3], (x, y, z))]
        return '[%s]={%s}' % (m[1], ','.join(v))
    return re.sub(r'\[(\d+)\]=\{([^}]*)\}', one, t)
def glidesmooth(t):  # two mid-clip camera jumps of the baked table are spread over the pictures around them: (first picture after the jump, pictures before, pictures after, share before)
    Q = {int(a): [float(x) for x in b.split(',')[:7]] + [b.split(',')[7]] for a, b in re.findall(r'\[(\d+)\]=\{([^}]*)\}', t)}
    wrap = lambda a: (a + 180) % 360 - 180; ss = lambda u: (lambda k: k * k * (3 - 2 * k))(max(0., min(1., u)))
    for f, n, m, w in ((1857, 40, 15, .7), (2386, 20, 35, .5)):
        J = []
        for i in range(7):
            d = lambda a, b: wrap(Q[b][i] - Q[a][i]) if i == 3 else Q[b][i] - Q[a][i]
            J.append(d(f - 1, f) - (d(f - 2, f - 1) + d(f, f + 1)) / 2)
        for k in range(n):
            for i in range(7): Q[f - 1 - k][i] += J[i] * w * ss(1 - k / n)
        for k in range(m):
            for i in range(7): Q[f + k][i] -= J[i] * (1 - w) * ss(1 - k / m)
    return re.sub(r'\[(\d+)\]=\{([^}]*)\}', lambda m: '[%s]={%s,%s}' % (m[1], ','.join('%.3f' % x for x in Q[int(m[1])][:7]), Q[int(m[1])][7]), t)
PATCH = [  # (module, old, new, times): every small change of ours to the package, so it can be told line by line. Version of 04:40 IST has our earlier ones inside
    # everything else of ours is in the kit since r24 (1 Jan); these two stay ours: cast hook, new day sky names
    ('Cast14', 'for _, m in PE.Cast:GetChildren() do if m.Name ~= "Hero"', 'require(script.Parent:WaitForChild("TiltCast"))(C, KT, {rig = rig, extra = extra, hair = hair, faces = faces, round = round, disc = disc, ell = ell, PE = PE})\n\t\tfor _, m in PE.Cast:GetChildren() do if m.Name ~= "Hero"', 1),
    ('Street14', '"bf5_day_"', '"ti7_day_"', 2),
    # 1 Jan 02:00: handovers as whole bodies, around the lamp post, and nobody vanishes at 2335
    ('TiltStage', 'S["c" .. c] = function(f) if E.nocarry or f < f0 or f >= f0 + N then return g(f) end local w = 1 - (f - f0 + 1) / (N + 1) w = w * w * (3 - 2 * w) local old = {} S["c" .. pc](f0 - 1) E.figs(function(p, r) old[p] = r:ToObjectSpace(p.CFrame) end) g(f) E.figs(function(p, r) local o = old[p] if o then local n = r:ToObjectSpace(p.CFrame) p.CFrame = r * n:Lerp(o, w) end end)', 'S["c" .. c] = function(f) local M = math.max(N, E.STAY[f0] or 0) if E.nocarry or f < f0 or f >= f0 + M then return g(f) end S["c" .. pc](f0 - 1) local old = E.bodies() g(f) local new = E.bodies() if f < f0 + N then local w = 1 - (f - f0 + 1) / (N + 1) w = w * w * (3 - 2 * w) E.handover(old, new, w, E.DETOUR[f0] or {}) end if E.STAY[f0] then E.leave(old, new, f - f0 + 1) end', 1),
    ('TiltStage', '\tfunction E.carry(s)', '\t-- a handover moves every person as one whole body (the torso leads, all else keeps its place at the torso), so nobody comes apart; DETOUR = way around a lamp post or another person, in road studs, biggest in the middle\n\tE.STAY = {} E.DETOUR = {[2482] = {turn = "Hero", Hero = V3(-3.5, .6, 0), Lily = V3(-3, 0, -3.2)}, [2530] = {Lily = V3(-4, 0, 0)}}\n\tlocal roots = {} function E.bodies() local r, o = T.R(), {} for name, w in C.who do local m = workspace.Cast:FindFirstChild(name) local q = roots[name] if m and not (q and q.Parent) then local v = 0 for _, p in m:GetDescendants() do if p:IsA("BasePart") and p.Name == "Torso" and p.Size.X * p.Size.Y * p.Size.Z > v then q = p v = p.Size.X * p.Size.Y * p.Size.Z end end roots[name] = q end\n\t\tif q and q.Position.Y > -300 then local c = r:ToObjectSpace(q.CFrame) local P = {} local function add(p) if p:IsA("BasePart") and p.Position.Y > -300 then P[p] = c:ToObjectSpace(r:ToObjectSpace(p.CFrame)) end end for _, p in m:GetDescendants() do add(p) end for _, l in C.AR[name] or {} do for _, e in l do add(e[1]) end end local k = name == "Hero" and workspace:FindFirstChild("Coat14") for _, p in k and k:GetDescendants() or {} do add(p) end o[name] = {c, P} end end return o end\n\tfunction E.leave(old, new, k) local r = T.R() local t = 1 - math.min(k, 12) / 12 local v = V3(-1.2 * (1 - t * t), 0, 0) for name, b in old do if not new[name] then C.who[name].hid = false for p, q in b[2] do p.CFrame = r * (b[1] + v) * q end end end end -- who is not in the new clip slides to a stop where he was, until the camera has passed\n\tfunction E.handover(old, new, w, det) local r = T.R() for name, a in new do local b = old[name] if b then local c = a[1]:Lerp(b[1], w) if det.turn == name then local x, g = b[1].Rotation:ToObjectSpace(a[1].Rotation):ToAxisAngle() if x.Z > 0 then x, g = -x, 2 * math.pi - g end c = CFrame.new(c.Position) * b[1].Rotation * CFrame.fromAxisAngle(x, g * (1 - w)) end c = c + (det[name] or V3(0, 0, 0)) * math.sin(math.pi * w) local on = {} for _, l in C.AR[name] or {} do local F = l.F[1] if a[2][F] and b[2][F] then for _, k in {"fist", "flat", "T"} do on[l[k][1]] = F end end end for p, q in a[2] do local F = on[p] p.CFrame = r * c * (b[2][p] and q:Lerp(b[2][p], w) or F and a[2][F]:Lerp(b[2][F], w) * a[2][F]:ToObjectSpace(q) or q) end end end end\n\tfunction E.carry(s)', 1),
    # 1 Jan 02:16 (boy at the gate): the new kit has its own way, ours is taken out
    # 1 Jan 04:05: four small repairs on the new kit, all in the changed pictures
    # clip 74: the boy's right hand was 2.7 studs from Lily's hand; Lily hangs 2.5 studs higher, so the hands really meet
    ('TiltClipsB', 'local J = W(LX - 4.0 + sw * .3, 1.5, 29.5)', 'local J = W(LX - 4.3 + sw * .3, 1.7, 30.8)', 1),
    ('TiltClipsB', 'up("Lily", LX - 5.1 + sw * .6, 29.7,', 'up("Lily", LX - 5.4 + sw * .6, 28.4,', 1),
    # clip 72: Lily was suddenly there in the corner at 2393; she slides in from below
    ('TiltClipsB', 'up("Lily", 11.4, z - 10.2 + 3.2 * ss(F[72], F[73], f),', 'up("Lily", 11.4, z - 10.2 - 6 * (1 - ss(F[71] - 1, F[71] + 24, f)) + 3.2 * ss(F[72], F[73], f),', 1),
    # clip 133: Shop and Pizza jumped aside at 4539; the row steps aside softly
    ('TiltClipsC', 'local w = ss(0, 1, 1.7 - abs(zz - z) / 3.2) A.pose', 'local soft_ = ss(F[132] - 1, F[132] + 11, f) b = b * soft_ local w = soft_ * ss(0, 1, 1.7 - abs(zz - z) / 3.2) A.pose', 1),
    # 1 Jan 04:25: clip 21 in the light of the approved review
    ('TiltClipsC', ', elmax = 30, azm = .45, xmin = -13, xmax = 13}) end, "day")', ', elmax = 30, azm = .45, xmin = -13, xmax = 13}) end, "sunrise")', 1),
    # 1 Jan 04:55: the held hands and the hand on the post must be seen
    ('TiltClipsB', '(hx - 2.5 - 11.4)', '(hx - 4.6 - 11.4)', 1),
    ('TiltClipsB', 'local J = W(hx - 1.4, 1.0, z - .1)', 'local J = W(hx - 2.3, 1.5, z + .3)', 1),
    ('TiltClipsB', 'local g2 = W(LX - .55, 1.9, 33.2) local d = RT(LX - 2.2 + sw * .15, 1.35, 33.3,', 'local g2 = W(LX - .45, 3.9, 31.9) local d = RT(LX - 2.2 + sw * .15, 1.35, 31.9,', 1),
    ('TiltClipsB', 'L = {g2, T.R():VectorToWorldSpace(V3(.3, .1, 1)), up_, "flat"', 'L = {g2, T.R():VectorToWorldSpace(V3(.8, .1, .6)), up_, "fist"', 1),
]
if __name__ == '__main__':
    if 'files' in sys.argv: files()
    if 'town' in sys.argv: town()
    modules()
