"""(Blender's python) last tools for the FINISHED file; one job at a time, guarded by guard.py, never starts Python.
v5_end.py small  file [first-last]  small copy made out of the finished 4K file: 432x768, sound, clip number and time -> look/small_end/part_NN.mp4 + index.html
v5_end.py steps  file               brightness of every picture against the filmed picture: a step at a piece border would be seen as flicker
v5_end.py decode file               decodes picture and sound completely, lists every error"""
import sys, os, json, time
sys.path.append(r"C:\Python313\Lib\site-packages")
import guard
R = "SHORT14_FOLDER/"; FF = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; END = 5229; W, H = 432, 768
B = [0,275,518,764,1020,1287,1549,1791,2050,2320,2584,2868,3123,3382,3655,3899,4148,4389,4632,4893,5229]
CSS = 'body{margin:0;background:#111;color:#eee;font:16px/1.5 Arial,sans-serif;padding:16px}h1{font-size:28px;margin:0 0 8px}h2{font-size:18px;margin:20px 0 6px}video{width:min(100%,432px);aspect-ratio:9/16;background:#000;display:block}'
def small(f, only=None):
    from PIL import Image, ImageDraw, ImageFont
    C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; S = [c["startFrame"] for c in C]
    F2 = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 17); O = R + "look/small_end/"; os.makedirs(O, exist_ok=True); N = 10; X = [round(END * k / N) for k in range(N + 1)]; end = X[only] if only else END; t0 = time.time(); clip = 0; html = ""
    d = guard.popen([FF, "-v", "error", "-hwaccel", "qsv", "-hwaccel_output_format", "qsv", "-c:v", "h264_qsv", "-i", f, "-map", "0:v", "-vf", "vpp_qsv=w=864:h=1536:format=nv12,hwdownload,format=nv12,scale=432:768:flags=area:in_color_matrix=bt709:in_range=tv,format=rgb24", "-f", "rawvideo", "-"], stdout=-1); e = None; k = -1
    def close():
        e.stdin.close()
        if e.wait(): guard.stop("ffmpeg ended with an error")
        print(p, round(os.path.getsize(O + p) / 1e6, 2), "MB", round(time.time() - t0), "s", flush=True)
    for i in range(end):
        if i in X:
            if e: close()
            k += 1; p = f"part_{k + 1:02d}.mp4"; a, b = X[k], X[k + 1]; html += f'<h2>Part {k + 1}, from {a // 1800}:{a / 30 % 60:04.1f}</h2><video controls playsinline preload="metadata" src="{p}"></video>'
            e = guard.popen([FF, "-y", "-v", "error", "-threads", "2", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", "30", "-i", "-", "-ss", str(a / 30), "-t", str((b - a) / 30), "-i", f, "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=nv12", "-c:v", "h264_qsv", "-preset", "veryslow", "-b:v", "1450k", "-maxrate", "3M", "-bufsize", "4M", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", O + p], stdin=-1)
        q = d.stdout.read(W * H * 3)
        if len(q) < W * H * 3: guard.stop(f"the film ends at picture {i}")
        while clip < len(S) and S[clip] <= i: clip += 1
        im = Image.frombytes("RGB", (W, H), q); g = ImageDraw.Draw(im); s = f"clip {clip}   {i // 1800}:{i / 30 % 60:05.2f}"; g.rectangle((0, 0, 12 + g.textlength(s, font=F2), 24), fill=(0, 0, 0)); g.text((6, 2), s, font=F2, fill=(255, 255, 255)); e.stdin.write(im.tobytes())
    close(); print("pictures after the end:", len(d.stdout.read(W * H * 3)) if not only else "test")
    if only: d.kill()
    open(O + "index.html", "w", encoding="utf-8").write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Winner Pays v2 finished film small copy</title><meta name="viewport" content="width=device-width"><style>{CSS}</style></head><body><h1>Winner Pays v2: the finished film, small copy</h1><p>Made out of the finished 4K file. 432 x 768, 30 pictures a second, with sound. Clip number and film time in the corner.</p>{html}</body></html>')
def steps(f):
    import numpy as np
    from PIL import Image
    w, h, K = 108, 192, 112; d = guard.popen([FF, "-v", "error", "-hwaccel", "qsv", "-hwaccel_output_format", "qsv", "-c:v", "h264_qsv", "-i", f, "-map", "0:v", "-vf", "vpp_qsv=w=432:h=768:format=nv12,hwdownload,format=nv12,scale=108:192:flags=area:in_color_matrix=bt709:in_range=tv,format=rgb24", "-f", "rawvideo", "-"], stdout=-1); E = []
    for i in range(END):
        q = d.stdout.read(w * h * 3)
        if len(q) < w * h * 3: break
        a = np.frombuffer(q, np.uint8).reshape(h, w, 3)[:K].astype(np.float32); im = Image.open(f"{R}frames_k2/{i:04d}.jpg"); im.draft("RGB", (225, 400)); o = np.asarray(im.convert("RGB").resize((w, h), Image.BOX))[:K].astype(np.float32); E.append((a - o).mean((0, 1)))
    E = np.array(E); s = np.abs(np.diff(E, axis=0)).max(1); print("pictures", len(E), "| mean brightness difference to the filmed pictures", E.mean(0).round(2), "| largest step between two pictures", round(float(s.max()), 2), "at", int(s.argmax()) + 1)
    print("steps at the piece borders:", {b: round(float(s[b - 1]), 2) for b in B[1:-1]}); print("steps over 0.8 of 255:", [(int(i) + 1, round(float(s[i]), 2)) for i in np.where(s > .8)[0]][:40])
def decode(f):
    d = guard.popen([FF, "-v", "error", "-threads", "4", "-i", f, "-map", "0", "-f", "null", "-"], stderr=-1); t = d.stderr.read().decode(errors="replace"); print("decoded completely, exit", d.wait(), "| errors:", t[:600] or "none")
if __name__ == "__main__":
    a = sys.argv[1:]; guard.start("end_" + a[0], 15, 1.5, 9); t0 = time.time()
    small(a[1], int(a[2]) if len(a) > 2 else None) if a[0] == "small" else steps(a[1]) if a[0] == "steps" else decode(a[1]); print(round(time.time() - t0), "s"); guard.report()
