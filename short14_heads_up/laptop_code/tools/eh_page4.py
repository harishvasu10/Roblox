"""python eh_page4.py sample|review : private page with the small video in parts, one picture per clip, every 12th (sample) or 36th (review) picture, Clutchmaw beside the design -> look/page_<name>/
Needs look/<name>_1.mp4 ... from eh_parts.py and the text look/<name>_notes.html"""
import sys, os, json, html, glob, shutil
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"; N = sys.argv[1]; O = R + f"look/page_{N}/"; os.makedirs(O, exist_ok=True); D = R + f"film/{N}/"
END, NC, ST, TI = {"sample": (1039, 32, 12, "Egg Hunt: the 30-second sample"), "review": (4924, 144, 36, "Egg Hunt: the full review video")}[N]
d = json.load(open(R + "kit/egg_hunt_full_clips.json", encoding="utf-8")); d = d if isinstance(d, list) else d["clips"]; C = [c for c in d if c["n"] <= NC]
def pic(i, w): return Image.open(D + f"{i:05d}.jpg").convert("RGB").resize((w, w * 16 // 9), Image.LANCZOS)
f = []
for c in C:
    i = min(c["endFrame"] - 1, c["startFrame"] + int((c["endFrame"] - c["startFrame"]) * .6)); pic(i, 360).save(O + f"c{c['n']:03d}.jpg", quality=80)
    f.append(f'<figure><img loading="lazy" src="c{c["n"]:03d}.jpg" width="360" height="640" alt="Clip {c["n"]}"><figcaption><b>{c["n"]}</b> {html.escape(c["text"])}</figcaption></figure>')
L = list(range(0, END, ST)); s = []
for k in range(0, len(L), 24):
    b = L[k:k + 24]; S = Image.new("RGB", (6 * 270, 480 * ((len(b) + 5) // 6)), (20, 20, 24))
    for j, i in enumerate(b):
        im = pic(i, 270); q = ImageDraw.Draw(im); q.rectangle((0, 0, 100, 16), fill=(0, 0, 0)); q.text((4, 2), f"clip {next(c['n'] for c in C if c['startFrame'] <= i < c['endFrame'])}  {i / 30:.1f} s", fill=(255, 255, 255)); S.paste(im, (j % 6 * 270, j // 6 * 480))
    n = f"every_{k // 24 + 1}.jpg"; S.save(O + n, quality=82); s.append(f'<img loading="lazy" class="w" src="{n}" width="{S.width}" height="{S.height}" alt="Pictures {b[0]} to {b[-1]}">')
a = Image.open(R + "kit/1c_teal_barn_compact.png").convert("RGB"); a = a.resize((a.width * 900 // a.height, 900), Image.LANCZOS); g = int(os.environ.get("CLUTCH", "240")); b = pic(g, 506); S = Image.new("RGB", (a.width + 506, 900)); S.paste(a, (0, 0)); S.paste(b, (a.width, 0)); S.save(O + "design.jpg", quality=86)
v = []
for k, p in enumerate(sorted(glob.glob(R + f"look/{N}_[0-9]*.mp4"), key=lambda p: int(p.rsplit("_", 1)[1][:-4])), 1): shutil.copy(p, O + f"part{k}.mp4"); v.append(f'<figure><video controls playsinline preload="metadata" src="part{k}.mp4" width="360" height="640"></video><figcaption><b>Part {k}</b></figcaption></figure>')
css = open(R + "look/page2/index.html", encoding="utf-8").read().split("<style>")[1].split("</style>")[0].replace("minmax(240px,1fr)", "minmax(200px,1fr)") + "img.w{width:100%;height:auto;display:block;margin:0 0 12px}video{width:100%;height:auto;background:#000}"
open(O + "index.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TI}</title>
<meta name="claude:search" content="Egg Hunt Short 13, {N} video in parts, sheet with every {ST}th picture, one picture for each clip">
<style>{css}</style></head><body><main>
<h1>{TI}</h1>
{open(R + f"look/{N}_notes.html", encoding="utf-8").read()}
<h2>The video</h2><div class="g">{"".join(v)}</div>
<h2>Clutchmaw beside the design</h2><img class="w" src="design.jpg" width="{S.width}" height="900" alt="Left the approved design, right Clutchmaw in the film">
<h2>One picture per clip</h2><div class="g">{"".join(f)}</div>
<h2>Every {ST}th picture</h2>{"".join(s)}
</main></body></html>''')
print(len(f), len(L), len(v), sum(os.path.getsize(O + x) for x in os.listdir(O)) // 1024, "KB", [(x, os.path.getsize(O + x) // 1024) for x in os.listdir(O) if os.path.getsize(O + x) > 3e6])
