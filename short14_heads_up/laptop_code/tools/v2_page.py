"""python v2_page.py check|phone : page folder of the V2 check copy (with clip numbers) or of the final phone copy (without numbers): video, parts of 3.9 MB, scene sheets -> v2_check_page / v2_final_page"""
import sys, os, hashlib, shutil, glob
R = r"SHORT14_FOLDER" + "\\"; X = sys.argv[1]; ck = X == "check"
P = R + ("v2_check_page\\" if ck else "v2_final_page\\"); os.makedirs(P, exist_ok=True)
for f in os.listdir(P):
    if f.startswith(("part_", "scene_")): os.remove(P + f)
b = open(R + ("butterfingers_v2_check.mp4" if ck else "butterfingers_final_phone.mp4"), "rb").read(); open(P + "video.mp4", "wb").write(b); names = []
for i in range(0, len(b), 3900000): n = f"part_{i // 3900000 + 1:02d}." + ("mp4" if i == 0 else "bin"); open(P + n, "wb").write(b[i:i + 3900000]); names.append(n)
sh = sorted(glob.glob(R + "look\\scene_??.jpg")); [shutil.copy(s, P + os.path.basename(s)) for s in sh]
css = open(R + "hook_page_v1\\index.html", encoding="utf-8").read(); css = css[css.index("<style>"):css.index("</style>") + 8]
T = "Butterfingers version 2, check copy" if ck else "Butterfingers, finished film"
open(P + "index.html", "w", encoding="utf-8").write(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{T}</title>
<meta name="claude:search" content="Private page with the whole animated Roblox-style Short Butterfingers with Mr. Lullaby in the style of The Chase, {'small check copy with clip numbers' if ck else 'phone copy of the finished film'}.">
{css}</head><body>
<header><div><h1>{T}</h1><p>{'The whole film in the style of The Chase. Every clip has its number in the top corner.' if ck else 'A phone copy of the finished 4K film, without clip numbers.'}</p></div></header>
<section><h2>The film, 2:49</h2><video controls playsinline preload="metadata" src="video.mp4"></video></section>
<section><h2>All 155 clips, scene by scene</h2><p>Start, middle and end of every clip.</p>{''.join(f'<img src="{os.path.basename(s)}" loading="lazy" style="margin:0 0 20px" alt="Pictures of scene {i + 1}">' for i, s in enumerate(sh))}</section>
<section><h2>Video in small parts</h2><p>The same file cut into {len(names)} parts, only for passing it on. Joined in this order they are the video again.</p><ol>{''.join(f'<li>{n}</li>' for n in names)}</ol><p>SHA-256 of the joined file: <code style="overflow-wrap:anywhere">{hashlib.sha256(b).hexdigest()}</code></p></section>
</body></html>""")
print(len(names), "parts", len(b), hashlib.sha256(b).hexdigest(), len(sh), "sheets")
