import json, sys
from PIL import Image, ImageDraw
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; cut = json.load(open(R + "source/cuts.json")); a, b = int(sys.argv[1]), int(sys.argv[2]); import math
c = 10; n = (b - a + 1); w, h = 150, 267; o = Image.new("RGB", (c * w * 1, ((n * 3 + c * 1 - 1) // c + 1) * h)); j = 0
o = Image.new("RGB", (12 * w, (n + 3) // 4 * h)); d = ImageDraw.Draw(o)
for i in range(a, b + 1):
    s, e = math.ceil(cut[i - 1] * 30 - 1e-3), math.ceil(cut[i] * 30 - 1e-3) - 1
    for f in (s, (s + e) // 2, e):
        o.paste(Image.open(R + f"frames_final/{min(f, 4072):04d}.jpg").resize((w, h)), (j % 12 * w, j // 12 * h)); d.text((j % 12 * w + 3, j // 12 * h + 2), f"{i}/{f}", fill="red"); j += 1
o.save(R + f"ends_{a}.jpg", quality=85)
