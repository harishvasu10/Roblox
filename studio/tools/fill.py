"""python fill.py: records the pictures missing in frames_final again and copies only those in"""
import json, os, subprocess, glob, shutil, sys
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; M = [f for f in range(4073) if not os.path.exists(R + f"frames_final/{f:04d}.jpg")]; print("missing", M, flush=True)
if M:
    json.dump([[max(0, f - 2), min(4073, f + 3)] for f in M], open(R + "reel.json", "w")); [os.remove(f) for f in glob.glob(R + "fast_fill_*.json")]
    subprocess.run([sys.executable, "-u", "fast.py", "0", "10", "0.3", "fill"], env=dict(os.environ, SENS="1", REEL="1"), check=True); subprocess.run([sys.executable, "-u", "allpick.py", "fill", "frames_fill"], check=True)
    for f in M: shutil.copy(R + f"frames_fill/{f:04d}.jpg", R + f"frames_final/{f:04d}.jpg")
print("now", len(glob.glob(R + "frames_final/*.jpg")))
