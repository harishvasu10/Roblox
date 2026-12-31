"""The 4K film in parts, so finished clips are done while others are still filmed. Uses the picture maker of k_final.py.
python k_parts.py part a-b [workers]   clips a to b -> look/parts/AAA-BBB.mp4 (4K, picture only) and AAA-BBB_p.mp4 (720p)
python k_parts.py join                 all parts + sound -> Backwards.mp4 and "Backwards phone copy.mp4" (parts must cover clips 1-184, no picture is made again)"""
import sys, os, json, time, subprocess, shutil, glob
AR = sys.argv[1:]; sys.argv = ["x", "none"]
import k_final as F
from collections import deque
if os.environ.get('IDLE'): F.LOW = 0x40 # while Studio films: only the time nobody else needs
from multiprocessing import Pool
R = "SHORT14_FOLDER/"; PD = R + "look/parts/"
CS = [c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))] + [4993]
BL = r"C:\Program Files\Blender Foundation\Blender 5.3\5.3\python\bin\python.exe"
def small(i):
    p = F.D + f"{i:04d}.jpg"
    if not os.path.exists(p): return None
    im = F.Image.open(p); im.draft("RGB", (450, 800)); return im.convert("RGB").resize((90, 160), F.Image.BOX).tobytes()
def start():
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x40 if os.environ.get('IDLE') else 0x4000)
def job(q): k, g = q; F.GN[k] = g; return F.bmp(k)
def gains(a, b):
    "brightness steps of Studio, only inside the pictures a..b-1 (k_gain.py on this part)"
    n = b - a; h = "{'descr': '|u1', 'fortran_order': False, 'shape': (%d, 160, 90, 3), }" % n; h += " " * (-(len(h) + 11) % 64) + "\n"; t = PD + f"g{a}"
    with Pool(3, start) as P, open(t + ".npy", "wb") as f:
        f.write(b"\x93NUMPY\x01\x00" + len(h).to_bytes(2, "little") + h.encode())
        for x in P.imap(small, range(a, b), 16): assert x, "a picture is missing"; f.write(x)
    s = open(R + "tools/k_gain.py", encoding="utf-8").read()
    for x, y in (("END = 4993", f"END = {n}"), ('R + "look\\\\k_small.npy"', repr(t + ".npy")), ('R + "look\\\\gain_k.json"', repr(t + ".json")), ("| {207}", "| {207}\ncuts = {c - %d for c in cuts if %d <= c < %d}" % (a, a, b))): assert s.count(x) == 1, x; s = s.replace(x, y)
    o = subprocess.run([BL, "-c", s], capture_output=True, text=True); print(o.stdout[-1500:], o.stderr[-600:], flush=True); assert o.returncode == 0
    return {int(k) + a: v for k, v in json.load(open(t + ".json")).items()}
def part(c0, c1, H):
    a, b = CS[c0 - 1], CS[c1]; miss = [i for i in range(a, b) if not os.path.exists(F.D + f"{i:04d}.jpg")]; assert not miss, miss[:20]
    os.makedirs(PD, exist_ok=True); assert shutil.disk_usage("C:/").free > 4.6 * 2**30, "too little space"; G = gains(a, b); t0 = time.time(); n = PD + f"{c0:03d}-{c1:03d}"; assert not os.path.exists(n + ".mp4"), "exists"
    c = "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"; tb = ["-video_track_timescale", "15360"]
    p = subprocess.Popen([F.FF, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "bmp", "-framerate", "30", "-i", "-", "-filter_complex", f"[0:v]split[x][y];[x]{c}[v];[y]scale=720:1280:flags=area:out_color_matrix=bt709:out_range=tv,format=yuv420p[w]",
        "-map", "[v]", "-c:v", "libx264", "-preset", "superfast", "-profile:v", "high", "-b:v", "80M", "-maxrate", "105M", "-bufsize", "160M", "-g", "60", "-threads", "8"] + F.BT + tb + [n + "_t.mp4", "-map", "[w]", "-c:v", "libx264", "-preset", "fast", "-crf", "23", "-maxrate", "5M", "-bufsize", "10M", "-threads", "2"] + F.BT + tb + [n + "_pt.mp4"], stdin=subprocess.PIPE, creationflags=F.LOW, cwd=F.F)
    q = deque()
    with Pool(H, start) as P:
        for k in range(a, b):
            q.append(P.apply_async(job, ((k, G.get(k)),)))
            if len(q) >= 3 * H: p.stdin.write(q.popleft().get())
            if (k - a) % 200 == 0: print(k, round((time.time() - t0) / 60, 1), "min", round(shutil.disk_usage("C:/").free / 2**30, 2), "GB free", flush=True)
        while q: p.stdin.write(q.popleft().get())
    p.stdin.close(); assert p.wait() == 0; os.replace(n + "_t.mp4", n + ".mp4"); os.replace(n + "_pt.mp4", n + "_p.mp4"); print("PART", n[-7:], b - a, "pictures", round(time.time() - t0), "s", round(os.path.getsize(n + ".mp4") / 1e6), "MB", flush=True)
def join():
    P = sorted(x for x in glob.glob(PD + "???-???.mp4")); e = 0
    for x in P: a, b = map(int, os.path.basename(x)[:7].split("-")); assert a == e + 1, (e, a); e = b
    assert e == 184, e
    for suf, out, br in ((".mp4", "Backwards.mp4", "320k"), ("_p.mp4", "Backwards phone copy.mp4", "160k")):
        assert not os.path.exists(R + out), out + " exists"; l = PD + "list" + suf + ".txt"; open(l, "w").write("".join(f"file '{x[:-4] + suf}'\n" for x in P))
        r = subprocess.run([F.FF, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", l, "-i", F.SND, "-map", "0:v", "-map", "1:a", "-c:v", "copy"] + ["-c:a", "aac", "-b:a", br, "-t", str(4993 / 30), "-movflags", "+faststart", R + out], capture_output=True, text=True, cwd=F.F); print(out, r.stderr[-400:], round(os.path.getsize(R + out) / 1e6, 1), "MB", flush=True); assert r.returncode == 0
if __name__ == "__main__":
    if AR[0] == "part": part(*map(int, AR[1].split("-")), int(AR[2]) if len(AR) > 2 else 5)
    if AR[0] == "join": join()
