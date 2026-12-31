"""small copy of ONLY the clips filmed again: 432x768, no sound, clip number and time -> look/small_v5r/part_NN.mp4 + index.html
Replaces v5_small2.py (which started itself endlessly). One part after the other, ONE ffmpeg at a time, never starts Python, pictures streamed one by one, guarded by guard.py.
python v5_small3.py              the real copy (5 parts)
python v5_small3.py test [GB]    2 parts of 60 pictures into look/small_test ; GB = other free-memory limit, to see it stop"""
import sys, os, time, shutil
import guard
G = [(0, 72), (220, 275), (321, 380), (1577, 1620), (2458, 2499), (2819, 2868), (2905, 3176), (3262, 3307), (3330, 3940), (4038, 4266), (4331, 4528), (4577, 4715), (4781, 4845)]
FF = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"
CSS = 'body{margin:0;background:#111;color:#eee;font:16px/1.5 Arial,sans-serif;padding:16px}h1{font-size:28px;margin:0 0 8px}h2{font-size:18px;margin:20px 0 6px}video{width:min(100%,432px);aspect-ratio:9/16;background:#000;display:block}img{max-width:100%}'
def tools():
    """the picture maker of v5_small.py (captions, clip number, time); only its functions, nothing that starts a process"""
    keep = sys.argv; sys.argv = ["x", "frames_k2", "v3"]; here = os.path.dirname(os.path.abspath(__file__)); e = {"__file__": here + "\\v5_small.py", "__name__": "small_tools"}
    t = open(here + "\\v5_small.py", encoding="utf-8").read().split("if ARG[:1] == ")[0]
    exec(compile(t, "v5_small.py (functions)", "exec"), e); sys.argv = keep; return e
def part(pic, L, out):
    p = guard.popen([FF, "-y", "-v", "error", "-threads", "2", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "432x768", "-framerate", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=nv12", "-c:v", "h264_qsv", "-preset", "veryslow", "-b:v", "1700k", "-maxrate", "3M", "-bufsize", "4M", "-movflags", "+faststart", out], stdin=-1)
    for i in L: p.stdin.write(pic(i).tobytes())
    p.stdin.close(); c = p.wait()
    if c: guard.stop(f"ffmpeg ended with {c}")
def main():
    test = sys.argv[1:2] == ["test"]; guard.start("small", 3 if test else 12, float(sys.argv[2]) if len(sys.argv) > 2 else None); t0 = time.time()
    e = tools(); pic, OF, R = e["pic"], e["OF"], e["R"]; O = R + ("look\\small_test\\" if test else "look\\small_v5r\\"); os.makedirs(O, exist_ok=True)
    L = [i for a, b in G for i in range(a, b)]; N = 2 if test else 5; L = L[:120] if test else L; X = [round(len(L) * k / N) for k in range(N + 1)]; H = ""
    for k in range(N):
        guard.check(); f = f"part_{k + 1:02d}.mp4"; q = L[X[k]:X[k + 1]]; os.path.exists(O + f) and not test or (part(pic, q, O + "half.mp4"), os.replace(O + "half.mp4", O + f))
        print(f, round(os.path.getsize(O + f) / 1e6, 2), "MB", len(q), "pictures, clips", OF[q[0]] + 1, "to", OF[q[-1]] + 1, f"{guard.memory()[0]:.1f} GB free", round(time.time() - t0), "s", flush=True)
        H += f'<h2>Part {k + 1}: clips {OF[q[0]] + 1} to {OF[q[-1]] + 1}</h2><video controls playsinline preload="metadata" src="{f}"></video>'
    if not test:
        for k in range(1, 5): shutil.copy(R + f"look\\r{k}.jpg", O + f"stills_{k}.jpg")
        H += "<h2>Stills</h2>" + "".join(f'<img src="stills_{k}.jpg" alt="Stills of the repaired clips, sheet {k}">' for k in range(1, 5))
        open(O + "index.html", "w", encoding="utf-8").write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Winner Pays v2 repaired clips</title><meta name="viewport" content="width=device-width"><style>{CSS}</style></head><body><h1>Winner Pays v2: the repaired clips</h1><p>Only the clips that were filmed again, one after the other, without sound. Clip number and film time in the corner.</p>{H}</body></html>')
    guard.report()
if __name__ == "__main__": main()
