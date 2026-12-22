"""python finish.py: pictures + sound -> video -> captions -> check pictures and phone copy"""
import subprocess, time, os
R = r"C:\Users\Admin\Downloads\roblox_studio_sample"; B = r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"; L = subprocess.BELOW_NORMAL_PRIORITY_CLASS; t = time.time()
def run(name, cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=L); o = r.stdout + r.stderr
    print(name, "exit", r.returncode, round(time.time() - t), "s", [l for l in o.splitlines() if l.startswith(("DONE", "CHK"))] or o[-400:], flush=True)
    if r.returncode: raise SystemExit(name + " failed")
run("join", [B, "-b", "--factory-startup", "--python-exit-code", "1", "-P", "encode_full.py", "--", "master"])
run("captions", ["node", "render.mjs", "--captions", "bubble_boy_captions.json", "--video", R + r"\bubble_boy_final_studio.mp4", "--frames", "4073", "--out", R + r"\bubble_boy_final_captions.mp4", "--concurrency", "6"], R + r"\captions_kit")
run("check", [B, "-b", "--factory-startup", "--python-exit-code", "1", "-P", "final_bl.py"])
