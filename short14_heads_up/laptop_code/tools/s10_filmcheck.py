"""python s10_filmcheck.py video.mp4 : length, black, repeated and odd pictures, jumps inside a clip, sound against the mix"""
import subprocess, sys, json
F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"; R = r"SHORT14_FOLDER"
v = sys.argv[1]; print(subprocess.run([F + r"\ffprobe.exe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_frames,duration", "-of", "compact=nk=0", v], capture_output=True, text=True, cwd=F).stdout)
p = subprocess.Popen([F + r"\ffmpeg.exe", "-v", "error", "-threads", "3", "-i", v, "-vf", "scale=54:96,format=gray", "-f", "image2pipe", "-c:v", "rawvideo", "-"], stdout=subprocess.PIPE, cwd=F); n = 54 * 96; L, D, last = [], [], None
while True:
    b = p.stdout.read(n)
    if len(b) < n: break
    L.append(sum(b) / n); D.append(None if last is None else sum(abs(x - y) for x, y in zip(b, last)) / n); last = b
print("pictures", len(L), "darkest", sorted((round(x, 1), i) for i, x in enumerate(L))[:4], "brightest", sorted((round(x, 1), i) for i, x in enumerate(L))[-3:])
print("same as the picture before:", [i for i, d in enumerate(D) if d is not None and d < .15])
C = json.load(open(R + r"\source\film\backwards_full_clips.json", encoding="utf-8")); S = {c["startFrame"] for c in C}; cl = lambda i: next(c["n"] for c in reversed(C) if c["startFrame"] <= i)
J = [(cl(i), i, round(D[i], 1)) for i in range(2, len(D) - 1) if i not in S and D[i] > 9 and D[i] > 2.5 * D[i - 1] and D[i] > 2 * D[i + 1]]; print("jumps inside a clip (clip, picture, size):", J)
print("one odd picture:", [(cl(i), i) for i in range(2, len(D) - 1) if i not in S and i + 1 not in S and D[i] > 8 and D[i + 1] > 8 and D[i] > 3 * D[i - 1]])
