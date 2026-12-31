"""(Blender's python) v2_seg.py caps            every caption once as a 4K picture (look/cap4k), quick
v2_seg.py run [minutes] [fast]       makes finished 4K pieces (look/seg4k/NN.mp4) of all pieces whose pictures are complete: brightness evened out, sharpened, enlarged, captions, Intel chip. Waits for more until the time is over. fast = normal priority
v2_seg.py join                       all pieces + sound -> Winner Pays.mp4, without encoding again
Same settings and first picture = key picture in every piece, so they join exactly."""
import hashlib, shutil, sys, os, json, time, subprocess, io, ctypes, statistics as st
sys.path.append(r"C:\Python313\Lib\site-packages")
H = os.path.dirname(os.path.abspath(__file__)); A = sys.argv[1:]; R = "SHORT14_FOLDER/"; D = R + "frames_k2/"; END = 5229; S4 = R + "look/seg4k/"; C4 = R + "look/cap4k/"
CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; os.makedirs(S4, exist_ok=True); os.makedirs(C4, exist_ok=True); FAST = "fast" in A; PRI = 0x4000 if FAST else 0x40
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; CUT = [c["startFrame"] for c in C]
SEG = [0]
for c in CUT:
    if c - SEG[-1] >= 240 and END - c >= 120: SEG.append(c)
SEG.append(END); SEG = list(zip(SEG, SEG[1:]))
if A[0] == "caps":
    sys.argv = ["x", "frames_k2", "v3"]; exec(open(H + "/s12_review.py", encoding="utf-8").read().split("\ndef one(i):")[0])
    s = open(r"HOME_FOLDER\Downloads\roblox_studio_locker_man\tools\lm_final4k.py", encoding="utf-8").read(); _4 = {}; exec(s[s.index("def word4"):s.index("\ndef one(i):")]); assert (Y["baselineY"] - 170) * 2 == 2330
    names, L = {}, []; Image.new("RGBA", (2160, 520), (0, 0, 0, 0)).save(C4 + "none.png")
    for i in range(END):
        k = CP[i] and (CP[i]["text"], CP[i]["color"])
        if k and k not in names:
            Y["outline"]["width"] = 10 if k[1].upper() == "#FF1414" else 7; names[k] = "w" + hashlib.md5(repr(k).encode()).hexdigest()[:12] + ".png"
            if not os.path.exists(C4 + names[k]): im = word4(*k)[0]; assert im.size == (2160, 520), im.size; im.save(C4 + "tmp.png", compress_level=1); os.replace(C4 + "tmp.png", C4 + names[k])
        L.append(names[k] if k else "none.png")
    json.dump(L, open(C4 + "list.json", "w")); print("captions", len(names)); sys.exit()
import numpy as np, guard
if A[0] == "run": guard.start("seg", float(A[1]) + 25, 1.0, 6)  # one run at a time, stops itself when memory gets short
from PIL import Image
if A[0] == "join":
    m = [i for i in range(len(SEG)) if not os.path.exists(S4 + f"{i:02d}.mp4")]; assert not m, ("pieces missing", m); out = "HOME_FOLDER/Downloads/Winner Pays v2.mp4"; assert not os.path.exists(out), "exists"
    open(S4 + "join.txt", "w").write("".join(f"file '{S4}{i:02d}.mp4'\n" for i in range(len(SEG))))
    subprocess.run([CC, "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", S4 + "join.txt", "-i", R + "source/s12_mix_v2_water_wuggy.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "volume=-0.4dB", "-c:a", "aac", "-b:a", "384k", "-ar", "48000", "-use_editlist", "0", "-t", f"{END / 30:.4f}", "-movflags", "+faststart+negative_cts_offsets", out[:-4] + " not ready.mp4"], check=True); os.rename(out[:-4] + " not ready.mp4", out); print(out, round(os.path.getsize(out) / 1e6), "MB"); sys.exit()
HOLD = {n for n, (a, b) in enumerate(SEG) for k in () if a <= CUT[k - 1] < b}  # clips with the creature's name: made last, only with the word 'names' in the command
CAPS = json.load(open(C4 + "list.json"))
def small(i): im = Image.open(f"{D}{i:04d}.jpg"); assert im.size == (1800, 3200), i; im.draft("RGB", (225, 400)); return np.asarray(im.convert("RGB").resize((90, 160), Image.BOX))
def gain(a0, b0): # same calculation as k_gain.py, for one piece
    P = {f: small(f) for f in range(a0, b0)}; rows = {}; cuts = {c for c in CUT if a0 <= c < b0}
    for f in range(a0 + 1, b0):
        a, b = P[f - 1].astype(np.float32), P[f].astype(np.float32); ok = (a > 12) & (a < 225) & (b > 12) & (b < 225); r = np.log(np.where(ok, b, 1) / np.where(ok, a, 1)); q = []
        for y in range(4):
            for x in range(3):
                v = r[y*40:y*40+40, x*30:x*30+30][ok[y*40:y*40+40, x*30:x*30+30]]
                if v.size > 300: q.append(float(np.median(v)))
        q = np.array(q) if q else np.zeros(1); rows[f] = (f, float(np.median(q)), float(np.percentile(q, 20)), float(np.percentile(q, 80)))
    hard = {a0} | {f for f in cuts if f > a0 and (rows[f][3] - rows[f][2] > .10 or abs(rows[f][1]) > .1)}; step, G, amb = {}, {}, []
    for f, r in rows.items():
        if f in hard: continue
        v = [rows[g][1] for g in range(f - 4, f + 5) if g != f and g in rows and g not in hard]; t = st.median(v) if v else 0; d = r[1] - t; lo, hi = r[2] - t, r[3] - t
        if .045 <= abs(d) <= .085 and (lo > .022 if d > 0 else hi < -.022) and r[3] - r[2] < .075: step[f] = 1 if d > 0 else -1
    h = sorted(hard) + [b0]
    for a, b in zip(h, h[1:]):
        q = [f for f in range(a + 1, b) if f in step]
        if not q: continue
        bad = [1 for x, y in zip(q, q[1:]) if step[x] == step[y]]; s = 0; lev = {}
        for f in range(a, b): s += step.get(f, 0); lev[f] = s
        vals = sorted(set(lev.values())); ref = max(vals, key=lambda v: sum(x == v for x in lev.values()))
        if bad or len(vals) > 2: amb.append((a, b, [(f, step[f]) for f in q])); continue
        for f, v in lev.items():
            if v != ref: G[f] = round(2.718281828 ** (-.0625 * (v - ref)), 4)
    d = lambda x, y: float(np.abs(P[x].astype(np.float32) - P[y].astype(np.float32)).mean()); odd = []
    for i in range(a0 + 1, b0 - 1):
        if i in cuts or i + 1 in cuts: continue
        x, y, z = d(i, i - 1), d(i, i + 1), d(i - 1, i + 1)
        if min(x, y) > 5 and z < .7 * min(x, y): odd.append((i, round(x, 1), round(y, 1), round(z, 1)))
    return G, amb, odd, [i for i in range(a0, b0) if P[i].mean() < 14]
RM = "HOME_FOLDER/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/"
YT = ["-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-pix_fmt", "yuv420p", "-b:v", "48M", "-maxrate", "60M", "-bufsize", "90M", "-bf", "2", "-g", "15", "-flags", "+cgop", "-x264-params", "open-gop=0:b-adapt=1:colorprim=bt709:transfer=bt709:colormatrix=bt709", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-video_track_timescale", "15360"]  # upload format wanted by the owner 28 Dec 2026
X264 = [RM + "ffmpeg.exe", "-y", "-hide_banner", "-loglevel", "error", "-f", "matroska", "-i", "-", "-r", "30"] + YT + ["-movflags", "+negative_cts_offsets", "-use_editlist", "0"]
def make(n):
    a, b = SEG[n]; t0 = time.time(); G, amb, odd, dark = gain(a, b); cap = S4 + f"{n:02d}.txt"; q = []
    for i in range(a, b):
        if q and q[-1][0] == CAPS[i]: q[-1][1] += 1
        else: q.append([CAPS[i], 1])
    open(cap, "w").write("ffconcat version 1.0\n" + "".join(f"file '{C4}{c}'\nduration {k / 30:.6f}\n" for c, k in q) + f"file '{C4}{q[-1][0]}'\n")
    fc = "[0:v]unsharp=5:5:0.42:5:5:0,scale=2160:3840:flags=lanczos:in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p[p];[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[c];[p][c]overlay=0:2330:eof_action=repeat:format=yuv420,format=yuv420p[v]"
    tmp = S4 + f"tmp_{n:02d}.mp4"; q1 = guard.popen([CC, "-y", "-hide_banner", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-f", "concat", "-safe", "0", "-i", cap, "-filter_complex", fc, "-map", "[v]", "-frames:v", str(b - a), "-c:v", "rawvideo", "-pix_fmt", "yuv420p", "-f", "matroska", "-"], stdin=subprocess.PIPE, stdout=subprocess.PIPE); p = q1; q2 = guard.popen(X264 + [tmp], stdin=q1.stdout, cwd=RM); q1.stdout.close()
    for k in range(a, b):
        d = open(D + f"{k:04d}.jpg", "rb").read()
        if k in G: im = Image.open(io.BytesIO(d)).convert("RGB").point([min(255, int(i * G[k] + .5)) for i in range(256)] * 3); f = io.BytesIO(); im.save(f, "JPEG", quality=97, subsampling=2); d = f.getvalue()
        p.stdin.write(d)
    p.stdin.close(); assert p.wait() == 0 and q2.wait() == 0, n; os.replace(tmp, S4 + f"{n:02d}.mp4"); print(f"piece {n} of {len(SEG)}: {a}-{b - 1} {os.path.getsize(S4 + f'{n:02d}.mp4') / 1e6:.0f} MB in {time.time() - t0:.0f} s | evened {len(G)} not clear {amb} odd {odd} dark {dark[:3]} {len(dark)} {time.strftime('%H:%M')}", flush=True)
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), PRI); T = time.time() + 60 * float(A[1] if len(A) > 1 else 1); PART = [int(x[1:]) for x in A if x[0] == "p" and x[1:].isdigit()]
if A[0] == "list": print(SEG, "held back", sorted(HOLD)); sys.exit()
while True:
    _j = json.load(open(R + "look/film4.json")); _s = sorted(_j.values())[len(_j) // 2]; have = {int(k) for k, v in _j.items() if v == _s or 'any' in A}; todo = [n for n in range(len(SEG)) if (not PART or n % 3 == PART[0]) and not os.path.exists(S4 + f"{n:02d}.mp4") and ('names' in A or n not in HOLD)]; go = [n for n in todo if ("only" not in os.environ or str(n) in os.environ["only"].split(",")) and all(i in have for i in range(*SEG[n]))]
    if not todo: print("ALL PIECES READY"); break
    left = END - len(have); need = 4.75 + left * .0006 if left > 0 else 1.75; room = shutil.disk_usage('C:/').free / 2**30 > need  # Studio needs 4.5 GB to go on filming
    if go and room: make(go[0]); continue
    if go and not left: print('little space, waiting', round(shutil.disk_usage('C:/').free / 2**30, 2), left, flush=True)
    if time.time() > T: print("waiting for pictures:", {n: sum(i not in have for i in range(*SEG[n])) for n in todo}); break
    time.sleep(10)
guard.report()
