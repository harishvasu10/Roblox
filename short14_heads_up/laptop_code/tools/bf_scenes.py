"""python bf_scenes.py frames_v1 [scene numbers]: one contact sheet per scene (start, middle, end of every clip) from the finished pictures -> look/scene_XX.jpg. The red marks at the side are y 480"""
import sys, os, json
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"; D = R + sys.argv[1] + "/"; J = json.load(open(R + "kit/studio_brief/butterfingers_full_clips.json", encoding="utf-8")); J = J if isinstance(J, list) else J["clips"]; cut = [c["startFrame"] for c in J] + [5070]
SC = [(1, 10), (11, 15), (16, 27), (28, 33), (34, 41), (42, 54), (55, 62), (63, 71), (72, 80), (81, 87), (88, 95), (96, 105), (106, 116), (117, 125), (126, 135), (136, 145), (146, 152), (153, 155)]
W = [int(a) for a in sys.argv[2:]] or range(1, len(SC) + 1); w, h, C = 200, 356, 13
for k in W:
    a, z = SC[k - 1]; it = [(n, q, f) for n in range(a, z + 1) for q, f in zip("amz", (cut[n - 1], (cut[n - 1] + cut[n] - 1) // 2, cut[n] - 1))]
    if not all(os.path.exists(f"{D}{f:04d}.jpg") for _, _, f in it): print("scene", k, "clips", a, "-", z, "not complete", [f for _, _, f in it if not os.path.exists(f"{D}{f:04d}.jpg")][:6]); continue
    o = Image.new("RGB", (w * min(C, len(it)), h * ((len(it) + C - 1) // C)))
    for i, (n, q, f) in enumerate(it):
        m = Image.open(f"{D}{f:04d}.jpg").convert("RGB").resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(m); d.rectangle((0, 0, 42, 13), fill=(0, 0, 0)); d.text((3, 1), f"{n} {q}", fill=(255, 255, 255)); d.line((0, 89, 6, 89), fill=(255, 0, 0)); d.line((w - 6, 89, w, 89), fill=(255, 0, 0)); o.paste(m, (i % C * w, i // C * h))
    o.save(R + f"look/scene_{k:02d}.jpg", quality=88); print("scene", k, "clips", a, "-", z, o.size)
