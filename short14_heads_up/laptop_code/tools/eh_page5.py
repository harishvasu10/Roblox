"""still page: one picture per clip 1..144 -> look/page5/index.html + pictures"""
import os, json, html
from PIL import Image
from eh_still_list import L, d, R
O = R + "look/page5/"; os.makedirs(O, exist_ok=True); f = []
for c, n in zip(d, L):
    k = c["n"]; im = Image.open(R + f"film/s144/{n:05d}.jpg").convert("RGB").resize((360, 640), Image.LANCZOS); im.save(O + f"c{k:03d}.jpg", quality=80)
    f.append(f'<figure><img src="c{k:03d}.jpg" width="360" height="640" loading="lazy" alt="Clip {k}"><figcaption><b>{k}</b> {html.escape(c["text"])}</figcaption></figure>')
css = open(R + "look/page2/index.html", encoding="utf-8").read().split("<style>")[1].split("</style>")[0].replace("minmax(240px,1fr)", "minmax(170px,1fr)")
notes = open(R + "look/page5_notes.html", encoding="utf-8").read()
open(O + "index.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Egg Hunt: one picture per clip, 1 to 144</title>
<meta name="claude:search" content="Egg Hunt Short 13, one test picture for each clip 1 to 144 with its script line, before filming">
<style>{css}</style></head><body><main>
<h1>Egg Hunt: one picture per clip, 1 to 144</h1>
<p>Small test pictures from Roblox Studio through the film camera, 29 December 2026, before filming. No captions yet. Under each picture is the line that is spoken there.</p>
<div class="g">{"".join(f)}</div>
{notes}
</main></body></html>''')
print(len(f), sum(os.path.getsize(O + x) for x in os.listdir(O)) // 1024, "KB")
