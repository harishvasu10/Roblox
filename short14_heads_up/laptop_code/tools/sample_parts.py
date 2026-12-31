"""python sample_parts.py A : own page of a sample with the video, the sheet and the same file in parts of 3.9 MB -> sample_page_A"""
import sys, os, hashlib, shutil
R = r"SHORT14_FOLDER" + "\\"; X = sys.argv[1]; P = R + f"sample_page_{X}\\"; os.makedirs(P, exist_ok=True)
for f in os.listdir(P):
    if f.startswith("part_"): os.remove(P + f)
b = open(R + f"butterfingers_sample_{X}_phone.mp4", "rb").read(); open(P + "video.mp4", "wb").write(b); names = []
for i in range(0, len(b), 3900000): n = f"part_{i // 3900000 + 1:02d}." + ("mp4" if i == 0 else "bin"); open(P + n, "wb").write(b[i:i + 3900000]); names.append(n)
shutil.copy(R + ("butterfingers_hook_sample_v1_sheet.jpg" if X == "A" else "butterfingers_hook_sample_B_sheet.jpg"), P + "sheet.jpg")
txt = {"A": "Mr. Lullaby is already over the scared girl in the first picture.", "B": "The Chase: Mr. Lullaby runs behind the girl in the first picture."}[X]
css = open(R + "hook_page_v1\\index.html", encoding="utf-8").read(); css = css[css.index("<style>"):css.index("</style>") + 8]
open(P + "index.html", "w", encoding="utf-8").write(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Butterfingers sample {X}</title>
<meta name="claude:search" content="Private review page for sample {X} of the first 30 seconds of the animated Roblox-style Short Butterfingers with Mr. Lullaby, also cut into small parts.">
{css}</head><body>
<header><div><h1>Butterfingers sample {X}</h1><p>{txt}</p></div></header>
<section><h2>The 30 seconds</h2><p>Clips 1 to 27. Every clip has its number in the top corner.</p><video controls playsinline preload="metadata" src="video.mp4"></video></section>
<section><h2>All 27 clips</h2><img src="sheet.jpg" loading="lazy" alt="One numbered picture from each of the 27 clips"></section>
<section><h2>Video in small parts</h2><p>The same file cut into {len(names)} parts, only a backup for passing it on. Joined in this order they are the video again.</p><ol>{''.join(f'<li>{n}</li>' for n in names)}</ol><p>SHA-256 of the joined file: <code style="overflow-wrap:anywhere">{hashlib.sha256(b).hexdigest()}</code></p></section>
</body></html>""")
print(names, len(b), hashlib.sha256(b).hexdigest())
