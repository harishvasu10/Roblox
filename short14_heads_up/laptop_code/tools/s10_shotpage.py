"""python s10_shotpage.py out_folder : one picture row (first, middle, last) for every camera shot of src/Shots10.luau, from the test pictures in look/f, and a private page index.html"""
import re, sys, os, json, html
from PIL import Image
R = "SHORT14_FOLDER/"; O = sys.argv[1]; os.makedirs(O, exist_ok=True)
C = [int(x) for x in re.search(r"cut = \{([\d,]+)\}", open(R + "src/Cuts10.luau", encoding="utf-8").read()).group(1).split(",")]
L = re.findall(r'^\t\{(\d+), (\d+), "([^"]+)".*?(?:, \{(\d+), (\d+)\})?\},$', open(R + "src/Shots10.luau", encoding="utf-8").read(), re.M); B = []
for i, (c0, c1, name, x, y) in enumerate(L):
    a, z = (int(x), int(y) - 1) if x else (C[int(c0) - 1], C[int(c1)] - 1); im = Image.new("RGB", (3 * 360 + 8, 640), "white")
    for k, f in enumerate((a, (a + z) // 2, z)): im.paste(Image.open(R + f"look/f/{f:04d}.jpg").convert("RGB").resize((360, 640), Image.LANCZOS), (k * 364, 0))
    im.save(f"{O}/s{i + 1:02d}.jpg", quality=82); B.append(f'<figure><img src="s{i + 1:02d}.jpg" alt="First, middle and last picture of shot {i + 1}" width="1088" height="640"><figcaption><b>{html.escape(name)}</b> {a / 30:.2f} to {(z + 1) / 30:.2f} s</figcaption></figure>')
open(O + "/index.html", "w", encoding="utf-8").write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Backwards test shots</title>
<meta name="claude:search" content="Test pictures of the 30 new camera shots for the first 31 seconds of the Short Backwards. Every row shows the first, middle and last picture of one shot.">
<style>:root{color-scheme:light dark;--bg:light-dark(#fff,#16100c);--ink:light-dark(#1b1410,#f6eee6)}:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Sofia Sans",system-ui,sans-serif}header,main{max-width:1240px;margin:auto;padding:24px 16px}h1{font-size:40px;line-height:1.05;margin:0 0 8px}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,520px),1fr));gap:24px;padding-top:0}figure{margin:0}img{width:100%;height:auto;display:block}figcaption{padding-top:6px}</style></head><body>
<header><h1>Backwards: 30 new camera shots</h1><p>First, middle and last picture of every shot, clips 1 to 35. Test pictures, not the finished film.</p></header><main>''' + "".join(B) + "</main></body></html>")
print(len(L), sum(os.path.getsize(f"{O}/{f}") for f in os.listdir(O)) // 1024, "KB")
