"""python k_check.py : the RBLX checklist page, after k_pass.py and (Blender python) s10_cam3.py look/cam.raw look/cam_shots.json
look/check/sheet1-3.jpg = middle picture of all 184 clips with clip numbers, look/check/index.html = sheets, camera numbers, look/check/notes.txt (one line per finding: 'clip | what')"""
import csv, html, json, os
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; O = R + "look/check/"; os.makedirs(O, exist_ok=True)
S = [c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))]; ft = ImageFont.truetype("C:/Windows/Fonts/tahomabd.ttf", 20); W, H, C = 224, 420, 10; N = 70
for k in range(0, 184, N):
    n = min(N, 184 - k); im = Image.new("RGB", (W * C, H * ((n + C - 1) // C)), (22, 18, 15)); d = ImageDraw.Draw(im)
    for i in range(n): x, y = i % C * W, i // C * H; im.paste(Image.open(f"{R}look/mid/{k + i + 1:03d}.jpg"), (x + 2, y + 2)); d.text((x + W // 2, y + 406), str(k + i + 1), font=ft, fill=(243, 235, 224), anchor="mm")
    im.save(f"{O}sheet{k // N + 1}.jpg", quality=84); print(f"sheet{k // N + 1}.jpg", os.path.getsize(f"{O}sheet{k // N + 1}.jpg") // 1000, "kB")
def way(r):
    x, y = float(r["x2"]), float(r["y2"]) ; z = float(r["zoom2"]); w = []
    if abs(x) >= 4: w.append("picture moves right" if x > 0 else "picture moves left")
    if abs(y) >= 4: w.append("down" if y > 0 else "up")
    if abs(z) >= 4: w.append("closer" if z > 0 else "away")
    return ", ".join(w) or "almost still"
rows = []; prev = None
for r in csv.DictReader(open(R + "look/cam_camera.csv")):
    f = int(r["first"]); c = max(i for i in range(184) if S[i] <= f) + 1; rows.append((c, r["seconds"], r["speed1"], r["speed2"], r["speed3"], way(r), r["one way"], r["turns back"]))
notes = [l.strip().split("|", 1) for l in open(O + "notes.txt", encoding="utf-8") if "|" in l] if os.path.exists(O + "notes.txt") else []
e = html.escape; tb = "".join("<tr>" + "".join(f"<td>{e(str(x))}</td>" for x in r) + "</tr>" for r in rows)
nt = "".join(f"<li><b>Clip {e(a.strip())}</b>: {e(b.strip())}</li>" for a, b in notes) or "<li>Nothing found.</li>"
open(O + "index.html", "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Backwards: RBLX checklist</title><meta name="claude:search" content="Short 10 Backwards RBLX checklist, middle picture of all 184 clips, camera numbers"><style>
body{{margin:0;background:#16120f;color:#f3ebe0;font:16px/1.5 system-ui,sans-serif}}main{{max-width:2240px;margin:auto;padding:20px 16px 48px}}img{{display:block;width:100%;height:auto;margin:0 0 16px}}.t{{overflow-x:auto}}table{{border-collapse:collapse;font-variant-numeric:tabular-nums}}td,th{{padding:3px 12px;border-bottom:1px solid #453a31;text-align:left}}
</style></head><body><main><h1>Backwards: RBLX checklist</h1><h2>What I found</h2><ul>{nt}</ul><h2>Middle picture of every clip</h2><img src="sheet1.jpg" alt="Clips 1 to 70"><img src="sheet2.jpg" alt="Clips 71 to 140"><img src="sheet3.jpg" alt="Clips 141 to 184"><h2>Camera numbers per shot</h2><p>Speed in % of the picture width per second.</p><div class="t"><table><tr><th>First clip</th><th>Seconds</th><th>Speed start</th><th>Middle</th><th>End</th><th>Direction</th><th>One way (1 = fully)</th><th>Turns back</th></tr>{tb}</table></div></main></body></html>"""); print(len(rows), "camera shots", len(notes), "notes")
