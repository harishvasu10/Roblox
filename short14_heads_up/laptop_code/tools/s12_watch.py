"""Small 720p copy of the review video in pieces under 3.9 MB for the coordinator: python s12_watch.py v1 -> watch_v1/"""
import sys, subprocess, os, hashlib
R = "SHORT14_FOLDER/"; F = "HOME_FOLDER/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/"; V = sys.argv[1]
src = f"{R}winner_pays_review_{V}_phone.mp4"; O = f"{R}watch_{V}/"; os.makedirs(O, exist_ok=True); out = f"{R}winner_pays_review_{V}_watch.mp4"
for k in "12": subprocess.run([F + "ffmpeg.exe", "-y", "-v", "error", "-i", src, "-c:v", "libx264", "-preset", "fast", "-b:v", "1680k", "-pass", k, "-passlogfile", R + "p3"] + (["-an", "-f", "null", "NUL"] if k == "1" else ["-c:a", "copy", "-movflags", "+faststart", out]), check=True, cwd=F, creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS)
b = open(out, "rb").read(); P = [b[i:i + 3900000] for i in range(0, len(b), 3900000)]
for i, p in enumerate(P, 1): open(f"{O}watch_{i:02d}.{"mp4" if i == 1 else "bin"}", "wb").write(p)
assert b"".join(open(f"{O}watch_{i:02d}.{"mp4" if i == 1 else "bin"}", "rb").read() for i in range(1, len(P) + 1)) == b
h = hashlib.sha256(b).hexdigest(); rows = "".join(f'<li><a href="watch_{i:02d}.{"mp4" if i == 1 else "bin"}">watch_{i:02d}.{"mp4" if i == 1 else "bin"}</a>: {len(p):,} bytes</li>' for i, p in enumerate(P, 1))
open(O + "index.html", "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Winner Pays watch copy 1</title>
<meta name="claude:search" content="Byte pieces of a small 720p copy of the Winner Pays review video 1, with the checksum of the joined file. For reading by Claude, not for watching on the page.">
<style>body{{margin:0;background:#24104a;color:#fff4dc;font:17px/1.55 "Trebuchet MS",Verdana,sans-serif}}main{{max-width:760px;margin:auto;padding:36px 16px}}h1{{font-size:36px;line-height:1.08}}a{{color:#ffc93c}}code{{overflow-wrap:anywhere}}</style></head><body><main>
<h1>Winner Pays watch copy 1</h1><p>A small 720p copy of the review video with sound, cut into {len(P)} pieces. Join them in order (plain bytes) to get one MP4 file.</p>
<p>Joined file: {len(b):,} bytes, sha256 <code>{h}</code></p><ol>{rows}</ol></main></body></html>""")
print(len(P), "pieces", len(b), h)
