"""REVIEW=1 in the environment: the same at 1080 x 1920 for the review film (list data/list_r2.json, pictures frames/r2). Films clips in true 4K: python film/film4k.py [clips ...]   (nothing = the list data/list4k.json, a clip leaves it when it starts; waits for new clips while data/wait4k exists)
Pictures: frames/k4/clip_001/00000.png = Studio's own lossless picture, 3840 x 2160 or a little more, lying on its side. Finished pictures are kept. Joined: out/k4/clip_001.mp4 by tools/join4k.py"""
import sys, os, time, json, shutil; import numpy as np; import film_all as A; from film_all import *
TMP = os.environ["LOCALAPPDATA"] + r"\Roblox\tmp-capture-storage"; SMALL = os.environ.get("REVIEW") == "1"; OUT = B + ("/frames/r2" if SMALL else "/frames/k4"); MOST = 6; LIST = B + ("/data/list_r2.json" if SMALL else "/data/list4k.json"); MINW, MINH = (1920, 1080) if SMALL else (3840, 2160)
SET4K = '''local S=shared.S11 game:GetService("StudioDeviceSimulatorService"):SetResolutionAsync(''' + ('1678,944' if SMALL else '3354,1887') + ''') task.wait(1) S.done={} S.fly=0 pcall(function() game:GetService("ChangeHistoryService"):ResetWaypoints() end) local CS,R=game:GetService("CaptureService"),game:GetService("RunService")
function S.snap(i,most) local z=os.clock() while S.fly>=most do task.wait(.02) if os.clock()-z>60 then return "stuck" end end S.fly+=1 local t0=os.time() CS:CaptureScreenshot(function(id) S.fly-=1 S.done[#S.done+1]=i.."="..tostring(id):match("%d+$") end) for k=1,3 do R.RenderStepped:Wait() end local r=table.concat(S.done," ") S.done={} return r end return tostring(workspace.CurrentCamera.ViewportSize)'''
LEFT = '''local own,T={},{} for _,M in shared.S11.mesh do own[M.part]=1 end local f=workspace:FindFirstChild("S11") for _,x in f:GetChildren() do if x:IsA("BasePart") and not own[x] and (x.Name:sub(1,5)=="rope_" or x.Name=="ropecopy" or shared.S11.mesh[x.Name]) then T[#T+1]=x.Name x:Destroy() end end local n=0 for _,x in f:GetChildren() do if x:IsA("BasePart") and not own[x] then n+=1 end end return #T.." ("..table.concat(T," ")..") others "..n'''      # pieces saved in the place file by an earlier run: nobody moves them and they show as grey blocks
class Shots:
    """matches Studio's numbers with the files on the disk: both count up in the same order, so the n-th number is the n-th new file"""
    def __init__(s, e): s.e = e; s.wait = {}; s.files = set(os.listdir(TMP)); s.num = {}; s.made = 0
    def note(s, r):
        assert r.strip() != "stuck", "Studio's pictures do not come out"
        for x in r.split(): a, b = x.split("="); s.num[int(b)] = int(a)
    def poll(s): s.note(s.e.lu('local S=shared.S11 local r=table.concat(S.done," ") S.done={} return r'))
    def finish(s, n):
        """waits until all n pictures of this clip are on the disk, then hands out {picture: file}"""
        t = time.time()
        while len(s.num) < n:
            if time.time() - t > 90: raise RuntimeError(f"only {len(s.num)} of {n} pictures came out")
            time.sleep(.15); s.poll()
        new = sorted((f for f in os.listdir(TMP) if f not in s.files), key=lambda f: int(f.split("-")[-1])); assert len(new) == n, (len(new), n)
        r = {s.num[k]: f for k, f in zip(sorted(s.num), new)}; s.files.update(new); s.num = {}; return r
def whole(p):
    with open(p, "rb") as f: h = f.read(24); f.seek(-8, 2); return h[:4] == b"\x89PNG" and f.read(8)[:4] == b"IEND" and int.from_bytes(h[16:20], "big") >= MINW and int.from_bytes(h[20:24], "big") >= MINH
def far(f, c, i):
    """share of the picture that looks different from the checked review picture (0 = same); None = there is no review picture"""
    from PIL import Image, ImageFilter; r = f"{B}/frames/r2/{name(c)}/{i:05d}.png"
    if SMALL or not os.path.exists(r): return None
    a, b = (np.asarray(Image.open(x).convert("RGB").resize((240, 135), Image.BOX).filter(ImageFilter.GaussianBlur(1)), np.int16) for x in (f, r)); return float((np.abs(a - b).max(2) > 22).mean())
def warm(e, c, i, G, q):
    """takes trial pictures until everything is loaded and the light is settled: the picture must look like the review picture"""
    t = time.time(); d = None; old = 9
    for k in range(40):
        G.note(e.lu(f"return shared.S11.snap({i},1)")); f = f"{TMP}/{list(G.finish(1).values())[0]}"; d = far(f, c, i); os.remove(f)
        if d is None or d < .004 or (k > 1 and d < .03 and abs(d - old) < .0004): break      # the same twice and only a soft difference: a shadow, nothing is missing (the checker looks at every picture again)
        old = d
        if time.time() - t > 60: print(f"{name(c)} picture {i}: still {d:.4f} different after {time.time()-t:.0f} s", flush=True); break
        if k in (3, 8):      # ropes that Studio shows as a block are made again
            for n in [n for n in NOW if str(n)[:5] == "rope_"]: NOW.pop(n)
            send(e, prep(e, q, 1.5))
        time.sleep(2)
    if d is not None: print(f"{name(c)} picture {i}: ready after {time.time()-t:.0f} s, {k+1} trials, difference {d:.4f}", flush=True)
def runs(L):
    """pieces of at most 24 pictures without gaps"""
    R = []
    for i in L:
        if R and R[-1][-1] == i - 1 and len(R[-1]) < 24: R[-1].append(i)
        else: R.append([i])
    return R
def film4k(e, c, Q, G):
    D = f"{OUT}/{name(c)}"; os.makedirs(D, exist_ok=True); L = [i for i in range(len(Q)) if not os.path.exists(f"{D}/{i:05d}.png")]; t0 = time.time(); stage(e, Q); t = time.time(); low = 9999; nxt = None; last = None; P = max(len(L) - 1, 0)
    for part in runs(L):          # handed over every 24 pictures, so a stop loses little
        if power(22): last = None; nxt = None
        for i in part:
            m = guard.mem()[0]; low = min(low, m)
            if m < 420: calm(e, G, Q); nxt = None; last = None
            send(e, nxt if nxt and last == i - 1 else prep(e, Q[i], .12 if last == i - 1 else 1.5)); nxt = None
            if i in (0, len(Q) // 2, len(Q) - 1):
                look(e, Q[i], Q, c); a = e.lu("return shared.S11.ropelist()").split(); b = sorted(f"rope_{k}_{len(v[0])}_{v[2]}" for k, v in (Q[i].get("rope") or {}).items())
                if a != b: raise RuntimeError(f"ropes of {name(c)} picture {i}: in Studio {a}, in the data {b}")
            if not SMALL and last != i - 1 and i == part[0]: warm(e, c, i, G, Q[i])
            box = {}; th = threading.Thread(target=lambda: box.update(r=e.lu(f"return shared.S11.snap({i},{MOST})"))); th.start()
            try: nxt = ahead(Q[i + 1]) if i + 1 < len(Q) else None
            finally: th.join()
            G.note(box["r"]); last = i
        for i, f in G.finish(len(part)).items(): assert whole(f"{TMP}/{f}"), (c, i, f); shutil.move(f"{TMP}/{f}", f"{D}/{i:05d}.png")
    n = len(L); print(f"{time.strftime('%H:%M')} {name(c)}: {len(Q)} pictures, {n} new, loading {t-t0:.0f} s, {(time.time()-t)/max(n,1):.2f} s each, lowest {low} MB,", guard.line(), "MISSING " + str(MISS) if MISS else "", flush=True); MISS.clear()
    json.dump({"n": len(Q), "at": time.time()}, open(D + "/done.json", "w"))
def calm(e, G, Q):
    """memory is short: lets the running pictures finish, then takes giant pieces out that this clip does not need; waits up to 3 minutes"""
    t = time.time(); first = True
    while (m := guard.mem()[0]) < 520:
        if time.time() - t > 180:
            if m >= 380: break
            raise MemoryError(f"only {m} MB free for 3 minutes, stopped")
        G.poll()
        if first and time.time() - t > 10:
            first = False; use = {v[0] for q in Q for v in q["mesh"].values()}
            for n in sorted(n for n in world17.GOT - use if n[:2] == "g_"): e.lu(f'return shared.S11.drop("{n}")'); world17.GOT.discard(n)
        time.sleep(1)
    print(f"{time.strftime('%H:%M')} memory was short, waited {time.time()-t:.0f} s, now {guard.mem()[0]} MB", flush=True)
def queue(): return json.load(open(LIST)) if os.path.exists(LIST) else []
if __name__ == "__main__":
    own = [int(x) for x in sys.argv[1:]]; G = None; e = None
    try:
        while True:
            L = own or queue()
            if not L:
                if not own and os.path.exists(B + "/data/wait4k"): time.sleep(10); continue
                break
            c = L[0]
            if own: own = own[1:]
            else: json.dump(L[1:], open(LIST + ".tmp", "w")); os.replace(LIST + ".tmp", LIST)
            Q = data(c); D = f"{OUT}/{name(c)}"
            if e is None: power(22); e = Engine(); world17.FLOOR = 480; begin(e, Q); world17.image(e, "gpalk"); PEOPLE.update(n for q in Q for n in q["act"]); print("old pieces out:", e.lu(LEFT).strip(), flush=True); print("viewport", e.lu(SET4K).strip(), flush=True); G = Shots(e)
            try: film4k(e, c, Q, G)
            except BaseException:
                if not own: L = [c] + queue(); json.dump(L, open(LIST + ".tmp", "w")); os.replace(LIST + ".tmp", LIST)      # the clip goes back to the front of the list
                raise
            if not own and len(sys.argv) > 1: break
        print("ALL DONE", flush=True)
    finally:
        if e:
            try: e.lu('game:GetService("StudioDeviceSimulatorService"):SetDeviceAsync("hd_720") task.wait(1) return 1')
            finally: e.close()