"""python s10_page.py -> page_pictures\\ : index.html, big_*.jpg (highlights) and clip_NNN.jpg (one picture of every recorded clip). No text on the pictures."""
import json, os, sys, html
from PIL import Image
R = r"SHORT14_FOLDER" + "\\"; O = R + "page_pictures\\"; os.makedirs(O, exist_ok=True)
C = json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8")); S = [c["startFrame"] for c in C] + [4993]
HI = [("Library, lamps on, Inkjaw and the crowd", 10), ("Families on the steps, outside at sunset", 390), ("Library, lamps out", 1242), ("Jake", 1593), ("Girl in the raincoat", 34), ("Ink shark", 178), ("Ink wolf", 1860), ("Classroom", 470), ("Hospital", 689), ("Library in the evening", 330),
      ("Ink rats", 2452), ("The golden star", 2596), ("Sunrise, Dad is back", 4820), ("Home", 4907)]
def src(f, small=False):
    a, b = f"{R}frames_v1/{f:04d}.jpg", f"{R}look/f/{f:04d}.jpg"; return b if small or not os.path.exists(a) else a
big = []; last = 0
for i, h in enumerate(HI):
    im = Image.open(src(h[1], len(h) > 2)).convert("RGB"); im.save(f"{O}big_{i + 1:02d}.jpg", quality=88); big.append((f"big_{i + 1:02d}.jpg", h[0] + (" (test picture)" if len(h) > 2 else "")))
cl = []
for n in range(1, 185):
    a, z = S[n - 1], S[n]; m = a + int((z - a) * .6); f = next((f for f in sorted(range(a, z), key=lambda q: abs(q - m)) if os.path.exists(f"{R}frames_v1/{f:04d}.jpg")), None)
    if f is None: continue
    Image.open(f"{R}frames_v1/{f:04d}.jpg").convert("RGB").resize((540, 960), Image.LANCZOS).save(f"{O}clip_{n:03d}.jpg", quality=85); cl.append(n)
fig = lambda s, t: f'<figure><a href="{s}"><img src="{s}" alt="{html.escape(t)}" loading="lazy" width="540" height="960"></a><figcaption>{html.escape(t)}</figcaption></figure>'
open(O + "index.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Backwards: pictures so far</title><meta name="claude:search" content="Picture gallery of the animated Short Backwards: big pictures of the places, people and ink creatures, then one picture of every recorded clip, named by clip number."><meta name="viewport" content="width=device-width,initial-scale=1"><style>
:root{{color-scheme:dark}}*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:#160f0b;color:#f7ead2;font:16px/1.5 Georgia,serif}}main{{max-width:1240px;margin:auto;padding:24px 16px 48px}}h1{{font-size:clamp(32px,6vw,52px);line-height:1.05;margin:0 0 8px}}h2{{font-size:28px;margin:40px 0 12px}}p{{margin:0 0 20px;max-width:68ch}}
.b,.c{{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(min(100%,210px),1fr))}}.c{{grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:10px}}figure{{margin:0}}img{{display:block;width:100%;height:auto;border-radius:6px}}figcaption{{padding:6px 2px;font-size:15px}}</style></head><body><main><h1>Backwards: pictures so far</h1><p>All {max(cl)} clips are recorded with the new light and framing.</p>
<div class="b">{"".join(fig(*q) for q in big)}</div><h2>One picture of every recorded clip</h2><div class="c">{"".join(fig(f"clip_{n:03d}.jpg", f"Clip {n}") for n in cl)}</div></main></body></html>''')
print(len(big), "big,", len(cl), "clips", "without a picture:", [n for n in range(1, max(cl) + 1) if n not in cl], round(sum(os.path.getsize(O + f) for f in os.listdir(O)) / 1e6, 1), "MB")
W = 216; sh = Image.new("RGB", (W * 7, 384 * 2))
for i, (p, _) in enumerate(big): sh.paste(Image.open(O + p).resize((W, 384)), (i % 7 * W, i // 7 * 384))
sh.save(R + "look/page_big.jpg", quality=88)
sh = Image.new("RGB", (100 * 20, 178 * ((len(cl) + 19) // 20)))
for i, n in enumerate(cl): sh.paste(Image.open(f"{O}clip_{n:03d}.jpg").resize((100, 178)), (i % 20 * 100, i // 20 * 178))
sh.save(R + "look/page_clips.jpg", quality=88)
