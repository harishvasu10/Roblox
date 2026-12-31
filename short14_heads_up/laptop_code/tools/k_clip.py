"""python k_clip.py a b name: an example clip at 1080x1920 out of frames_k (pictures a to b-1) with captions and the finished sound, under 11 MB, two slow helpers only, so filming is not disturbed.
-> look/clip/<name>.mp4 and pieces of 3.8 MB"""
import sys, os
B = sys.argv[1:]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = ["x", "none"]
exec(open(HERE + "\\k_final.py", encoding="utf-8").read().split("\nif __name__")[0].replace("os.path.abspath(__file__)", repr(HERE + "\\k_final.py")))
def small(k):
    im = Image.open(D + f"{k:04d}.jpg").convert("RGB").resize((1080, 1920), Image.LANCZOS)
    if CP[k]:
        w, y = word4(CP[k]["text"], CP[k]["color"]); w = w.resize((w.width // 2, w.height // 2), Image.LANCZOS); im.paste(w, (0, y // 2), w)
    f = io.BytesIO(); im.save(f, "BMP"); return f.getvalue()
if __name__ == "__main__":
    a, b = int(B[0]), int(B[1]); O = R + "look\\clip\\"; os.makedirs(O, exist_ok=True); out = O + B[2] + ".mp4"; t0 = time.time(); start()
    rate = int(10.4e6 * 8 / ((b - a) / 30) / 1000) - 170
    p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "bmp", "-framerate", "30", "-i", "-", "-ss", str(a / 30), "-t", str((b - a) / 30), "-i", SND, "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-preset", "veryfast", "-b:v", f"{rate}k", "-maxrate", f"{int(rate * 1.5)}k", "-bufsize", f"{rate * 2}k", "-threads", "2"] + BT + ["-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], stdin=subprocess.PIPE, creationflags=LOW, cwd=F)
    with Pool(2, start) as P:
        q = deque()
        for k in range(a, b):
            q.append(P.apply_async(small, (k,)))
            if k % 60 == 0: print(k, round(time.time() - t0), 's', flush=True)
            if len(q) >= 6: p.stdin.write(q.popleft().get())
        while q: p.stdin.write(q.popleft().get())
    p.stdin.close(); assert p.wait() == 0
    s = open(out, "rb").read(); n = 0
    for i in range(0, len(s), 3800000): open(O + f"{B[2]}_{n}.bin", "wb").write(s[i:i + 3800000]); n += 1
    print(len(s), "bytes", n, "pieces", round(time.time() - t0), "s", rate, "kbit", flush=True)
