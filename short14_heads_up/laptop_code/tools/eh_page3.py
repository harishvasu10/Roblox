"""still page: one picture per clip 1..32 -> look/page3/index.html + pictures"""
import os, json, html
from PIL import Image
R = "SHORT14_FOLDER/"; O = R + "look/page3/"; os.makedirs(O, exist_ok=True)
L = [10,38,70,90,110,138,168,195,222,258,300,340,372,405,440,466,490,535,582,615,642,668,700,727,762,808,850,892,936,975,1010,1034]
d = json.load(open(R + "kit/egg_hunt_full_clips.json", encoding="utf-8")); d = d if isinstance(d, list) else d.get("clips") or list(d.values())[0]; T = {c["n"]: c for c in d}; f = []
for i, n in enumerate(L):
    im = Image.open(R + f"film/stills/{n:05d}.jpg").convert("RGB"); im = im.resize((430, 764), Image.LANCZOS); im.save(O + f"c{i + 1:02d}.jpg", quality=84)
    f.append(f'<figure><img src="c{i + 1:02d}.jpg" width="430" height="764" alt="Clip {i + 1}"><figcaption><b>{i + 1}</b> {html.escape(T[i + 1]["text"])}</figcaption></figure>')
css = open(R + "look/page2/index.html", encoding="utf-8").read().split("<style>")[1].split("</style>")[0].replace("minmax(240px,1fr)", "minmax(200px,1fr)")
open(O + "index.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Egg Hunt: one picture per clip, 1 to 32</title>
<meta name="claude:search" content="Egg Hunt Short 13, still sheet of the sample, one picture for each clip 1 to 32 with its script line">
<style>{css}</style></head><body><main>
<h1>Egg Hunt: one picture per clip, 1 to 32</h1>
<p>Straight from Roblox Studio through the film camera, 28 December 2026, late evening. No captions or clip numbers yet. Under each picture is the line that is spoken there.</p>
<div class="g">{"".join(f)}</div>
<h2>Still weak</h2>
<ul><li>Clip 11: the woman at the door is seen from behind, so her face is hidden.</li>
<li>Clip 15: the baskets stand in a row on the stones; the long line of children is only partly in the picture.</li>
<li>Clip 23: the two halves of the blue egg are small.</li>
<li>Clip 24: the lower part of the schoolyard is still rather empty.</li></ul>
</main></body></html>''')
print(len(f), sum(os.path.getsize(O + x) for x in os.listdir(O)) // 1024, "KB")

