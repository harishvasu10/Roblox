"""python voice_v4.py: source/locker_voice_v4.wav = v3 with the scream 1.25x faster at the same pitch (starts at the same moment, silence after it), still the full length.
Also puts the measured word starts into source/word_times.json (old one kept as word_times_before_v4.json) and prints the captions check."""
import wave, array, subprocess, json, os, shutil
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; F = R + "captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/"; S = R + "source/"
w = wave.open(S + "locker_voice_v3.wav"); sr = w.getframerate(); v = array.array("h", w.readframes(w.getnframes())); n = len(v)
def put(p, x): o = wave.open(p, "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(x.tobytes()); o.close()
a, b = int(143.74 * sr), int(144.82 * sr); put(R + "t_scream.wav", v[a:b]); subprocess.run([F + "ffmpeg.exe", "-y", "-v", "error", "-i", R + "t_scream.wav", "-af", "atempo=1.25", R + "t_scream2.wav"], check=True, cwd=F)
q = wave.open(R + "t_scream2.wav"); x = array.array("h", q.readframes(q.getnframes())); assert q.getframerate() == sr and q.getnchannels() == 1; f = int(.004 * sr)
for i in range(f): x[i] = int(x[i] * i / f + v[a + i] * (1 - i / f)); x[-1 - i] = int(x[-1 - i] * i / f)
print("scream part", (b - a) / sr, "->", len(x) / sr); x.extend([0] * (b - a - len(x))); out = v[:a] + x[:b - a] + v[b:]; assert len(out) == n; put(S + "locker_voice_v4.wav", out)
if not os.path.exists(S + "word_times_before_v4.json"): shutil.copy(S + "word_times.json", S + "word_times_before_v4.json")
W = json.load(open(S + "word_times_before_v4.json", encoding="utf-8")); NEW = {(18.32, "max"): 18.04, (71.74, "okay"): 71.70, (81.70, "max"): 81.51, (84.28, "slam"): 84.07, (115.68, "no"): 115.54, (120.24, "slam"): 119.97, (129.02, "boo"): 128.86, (132.06, "locker"): 131.96, (144.40, "aaa"): 143.77, (160.60, "slam"): 160.25, (167.28, "nope"): 167.10}
done = 0
for i, q in enumerate(W):
    for (t, k), z in NEW.items():
        if abs(q[0] - t) < .015 and q[2].lower().strip('"').startswith(k):
            q[0] = z; done += 1
            if i and W[i - 1][1] > z: W[i - 1][1] = z
            if k == "aaa": q[1] = 144.52
assert done == len(NEW), done; json.dump(W, open(S + "word_times.json", "w", encoding="utf-8"), ensure_ascii=False); print("words moved", done)
