"""python eh_page10.py : one small still per finished town shot -> look/page10 (light work: small pictures only)"""
import os, re, json
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; O = R + "look/page11/"; os.makedirs(O, exist_ok=True)
T = [(1, 5, "Night"), (2, 30, "Night"), (4, 90, "Night"), (7, 165, "Night"), (9, 215, "Early morning"), (12, 340, "Early morning"), (15, 450, "Sunset"), (20, 610, "Sunset"), (23, 700, "Sunset"), (29, 925, "Sunset"), (31, 1000, "Sunset"), (34, 1060, "Midday"), (36, 1152, "Late sunset"),
     (57, 1840, "Late sunset"), (60, 1935, "Late sunset"), (62, 2010, "Late sunset"), (84, 2820, "Noon"), (86, 2885, "Noon"), (88, 2930, "Noon"), (89, 2960, "Noon"), (90, 3000, "Late afternoon"), (93, 3110, "Late afternoon"), (94, 3150, "Late sunset"), (97, 3235, "Night"), (99, 3300, "Night"), (104, 3465, "Night"), (112, 3745, "Night"), (123, 4115, "Night"), (125, 4180, "Sunset"), (128, 4250, "Late sunset"), (131, 4380, "Night"), (138, 4680, "Early morning"), (142, 4860, "Sunrise")]
T = sorted(T + [(50, 1550, 'Park'), (52, 1645, 'In the bush'), (53, 1655, 'In the bush'), (55, 1760, 'In the bush'), (56, 1802, 'Park'), (65, 2110, 'Bedroom, night'), (66, 2150, 'Bedroom, night'), (69, 2230, 'Bedroom, night'), (71, 2290, 'Closet, light is being repaired'), (72, 2310, 'Closet, light is being repaired'), (74, 2410, 'Closet, light is being repaired'), (75, 2462, 'Living room'), (77, 2542, 'Living room'), (78, 2582, 'Stairs'), (80, 2642, 'Yard'), (81, 2702, 'Yard'), (83, 2762, 'Hall'), (87, 2915, 'School'), (101, 3380, 'Night'), (103, 3437, 'Night')])
J = json.load(open(R + "kit/egg_hunt_full_clips.json", encoding="utf-8")); J = J if isinstance(J, list) else J.get("clips") or list(J.values())[0]
def clipof(f): return max(q["n"] for q in J if q["startFrame"] <= f)
RP = [(2, 83, 123, "Night"), (5, 279, 322, "Early morning"), (6, 322, 357, "Early morning"), (11, 653, 718, "Sunset"), (25, 1541, 1585, "Park"), (29, 1767, 1814, "Park"), (33, 2045, 2132, "Bedroom, night"), (35, 2174, 2241, "Bedroom, night"), (36, 2241, 2297, "Closet"), (37, 2297, 2328, "Closet"), (38, 2328, 2438, "Closet"), (48, 2923, 2946, "Noon")]
T = [q for q in T if not any(x <= q[1] < y for _, x, y, _ in RP) and q[0] < 98]
BL = {}
for k, x, y, n in RP:
    f = min(y - 4, x + (y - x) * 2 // 3); ok = os.path.exists(R + f"film/review/{f:05d}.jpg")
    if not ok:
        z = [int(v[:5]) for v in os.listdir(R + "film/h1") if v[:5].isdigit() and x <= int(v[:5]) < y]
        if not z: continue
        f = min(z, key=lambda v: abs(v - f)); BL[f] = 1
    T.append((clipof(f), f, n + (", filmed again" if ok else ", test picture")))
for f, n in [(3280, "Night"), (3310, "Night"), (3372, "Green egg, empty"), (3434, "Yellow egg"), (3465, "Night"), (3520, "Night"), (3570, "Mom comes"), (3592, "Mouth opens"), (3625, "Inside the mouth"), (3707, "The egg shakes"), (3746, "Night"), (3785, "Hatching"), (3824, "Hatching"), (3876, "Hatched"), (3915, "Little henhouse"), (3954, "Little henhouse"), (3967, "It falls over"), (3993, "Eggs come back here"), (4060, "Eggs come back here"), (4086, "Lights on"), (4115, "Night"), (4136, "It runs home"), (4184, "Sunset"), (4252, "Late sunset"), (4304, "Night"), (4388, "Doors open"), (4460, "Inside"), (4496, "Inside"), (4532, "Inside"), (4568, "Slide"), (4628, "Tucked in"), (4664, "Early morning"), (4736, "Walking home"), (4796, "Sunrise"), (4840, "Sunrise"), (4870, "Sunrise"), (4900, "Ending"), (4920, "Last picture")]: T.append((clipof(f), f, n))
T.sort(key=lambda q: q[1])
ft = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 26); h = []
for c, f, n in T:
    p = R + f"film/review/{f:05d}.jpg"
    if not os.path.exists(p) and f in BL: p = R + f"film/h1/{f:05d}.jpg" # test pictures of the repaired shots
    if not os.path.exists(p): continue
    im = Image.open(p).convert("RGB"); im = im.resize((432, 768), Image.LANCZOS); d = ImageDraw.Draw(im); s = f"{c}  {n}"; w = d.textlength(s, ft); d.rectangle((0, 0, w + 24, 42), fill=(16, 18, 24)); d.text((12, 6), s, font=ft, fill="white"); q = f"p_{f:05d}.jpg"; im.save(O + q, quality=82); h.append(f'<figure><img src="{q}" width=432 height=768 loading=lazy alt="Clip {c}, {n}"><figcaption><b>Clip {c}</b><br>{n}</figcaption></figure>')
n = len(os.listdir(R + "film/review"))
open(O + "index.html", "w", encoding="utf-8").write('''<!DOCTYPE html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Egg Hunt: finished shots</title><meta name="claude:search" content="Egg Hunt Short 13 stills of the finished town shots with the new road and light"><style>
:root{--b:#f6f4f0;--t:#22242a;--m:#646770}@media(prefers-color-scheme:dark){:root{--b:#17181c;--t:#efeeea;--m:#a5a8b0}}body{margin:0;background:var(--b);color:var(--t);font:17px/1.45 system-ui,sans-serif}main{max-width:1100px;margin:auto;padding:24px 16px 60px}h1{font-size:28px;margin:0 0 6px}p{margin:0 0 20px;color:var(--m);max-width:65ch}img{width:100%;height:auto;display:block;border-radius:6px}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:20px 12px}figure{margin:0}figcaption{font-size:15px;color:var(--m);margin-top:6px}b{color:var(--t)}</style></head><body><main><h1>Finished shots</h1><p>The hatching starts at clip 114 and the ending at clip 132. A few repaired shots are still being filmed and show a test picture. In clip 108 and in clips 119 to 122 the spilled eggs come back on the street when I film them again. Captions and sound come at the end.</p><div class=g>''' + "".join(h) + "</div></main></body></html>")
print(len(h), "stills;", " ".join(sorted(x for x in os.listdir(O) if x.endswith("jpg"))), "| pictures", n)
