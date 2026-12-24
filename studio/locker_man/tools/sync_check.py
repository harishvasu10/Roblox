"""python sync_check.py: sound inside the 4K files against the sound it was made from (shift in milliseconds at the start, middle and end), and song level."""
import subprocess, array, math, wave
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; F = R + "captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/"
def rd(p, a, d): subprocess.run([F + "ffmpeg.exe", "-y", "-v", "error", "-i", p, "-vn", "-ss", str(a), "-t", str(d), "-ac", "1", "-ar", "8000", R + "t_sync.wav"], check=True, cwd=F); w = wave.open(R + "t_sync.wav"); return array.array("h", w.readframes(w.getnframes()))
for v, w in (("locker_man_final_4k_music.mp4", "v3_voice_sfx_song.wav"), ("locker_man_final_4k_nomusic.mp4", "v3_voice_sfx.wav")):
    for t in (3, 84, 158):
        a, b = rd(R + v, t, 3), rd(R + "source/" + w, t, 3); n = min(len(a), len(b)) - 800; best = max(range(-800, 801, 1), key=lambda s: sum(a[i + s] * b[i] for i in range(800, n, 7)))
        x = sum(a[i + best] * b[i] for i in range(800, n)) / math.sqrt(sum(a[i + best] ** 2 for i in range(800, n)) * sum(b[i] ** 2 for i in range(800, n))); print(v, t, "s: shift", best / 8, "ms, same", round(x, 4))
