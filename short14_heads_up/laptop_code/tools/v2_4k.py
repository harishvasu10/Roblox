"""The finished 4K of Short 12 out of frames_k2 (1800x3200), same way as k_fast.py of Short 10.
python v2_4k.py caps          look/caps12.mov : all captions, drawn at 4K
python v2_4k.py small         look/k2_small.npy (small copies) ; then Blender's python v2_4k.py gain -> look/gain_k2.json (evens out Studio's jumps in brightness) and a list of odd pictures
python v2_4k.py test a b name pictures a..b-1 -> look/name.mp4, with the time
python v2_4k.py film          Winner Pays.mp4 (2160x3840, 30 pictures a second, about 80 Mbps) with sound, no clip numbers
python v2_4k.py phone         winner_pays_v3_final_720p.mp4 out of the 4K"""
import sys, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); A = sys.argv[1:]; R = "SHORT14_FOLDER/"
def src(n, L):
    t = open(H + "/" + n, encoding="utf-8").read()
    for a, b in L: assert a in t, (n, a); t = t.replace(a, b)
    return t
if A[0] == "caps":
    sys.argv = ["x", "frames_k2", "v3"]; exec(open(H + "/s12_review.py", encoding="utf-8").read().split("\ndef one(i):")[0])
    s = open(r"HOME_FOLDER\Downloads\roblox_studio_locker_man\tools\lm_final4k.py", encoding="utf-8").read(); _4 = {}; exec(s[s.index("def word4"):s.index("\ndef one(i):")])
    y = (Y["baselineY"] - 170) * 2; assert y == 2330, y; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; t0 = time.time()
    p = subprocess.Popen([CC, "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "2160x520", "-framerate", "30", "-i", "-", "-pix_fmt", "argb", "-c:v", "qtrle", "-g", "150", R + "look/caps12.mov"], stdin=subprocess.PIPE, creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS); no = bytes(2160 * 520 * 4); c = {}
    for i in range(END):
        k = CP[i] and (CP[i]["text"], CP[i]["color"])
        if k and k not in c: Y["outline"]["width"] = 10 if k[1].upper() == "#FF1414" else 7; c = {k: word4(*k)[0].tobytes()} # his red words get a thicker black edge
        p.stdin.write(c[k] if k else no)
    p.stdin.close(); assert p.wait() == 0; print("caps", round(os.path.getsize(R + "look/caps12.mov") / 1e6, 1), "MB", round(time.time() - t0), "s")
elif A[0] == "small":
    t = src("k_small.py", [("frames_k/", "frames_k2/"), ("END = 4993", "END = 5229"), ("k_small.npy", "k2_small.npy")]); q = H + "/v2_small_run.py"; open(q, "w", encoding="utf-8").write(t); subprocess.run([sys.executable, q], check=True)
elif A[0] == "gain":
    t = src("k_gain.py", [("END = 4993", "END = 5229"), ("k_small.npy", "k2_small.npy"), ("gain_k.json", "gain_k2.json"), ("source/film/backwards_full_clips.json", "kit/winner_pays_full_clips.json"), (" | {207}", "")]); exec(t)
else:
    t = src("k_fast.py", [("frames_k/", "frames_k2/"), ("source/s10_mix_tp.wav", "source/s12_mix_v2.wav"), ("look/caps.mkv", "look/caps12.mov"), ("gain_k.json", "gain_k2.json"), ("range(4993)", "range(5229)"), ("0, 4993", "0, 5229"), ("Backwards phone copy.mp4", "winner_pays_v3_final_720p.mp4"), ("Backwards.mp4", "Winner Pays.mp4")]); sys.argv = ["x"] + A; __file__ = H + "/k_fast.py"; exec(t)
