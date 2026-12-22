from PIL import Image, ImageDraw, ImageFont
import json, os
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; C = json.load(open(R + "captions_kit/bubble_boy_captions.json", encoding="utf-8")); cut = json.load(open(R + "source/cuts.json"))
S = []
for i in range(1, 123):
    im = Image.open(R + f"stills/{i}.jpg").convert("RGB"); w = 216; im = im.resize((w, w * 16 // 9)); d = ImageDraw.Draw(im); m = (cut[i - 1] + cut[i]) / 2
    t = max((c for c in C if c["start"] < cut[i] and c["end"] > cut[i - 1]), key=lambda c: len(c["text"]), default=None)
    d.text((w / 2, 1335 / 5), t["text"] if t else "", font=ImageFont.truetype(r"C:\Windows\Fonts\tahomabd.ttf", 18), fill="white", stroke_width=1, stroke_fill="black", anchor="ms"); d.text((3, 2), str(i), fill="red", font=ImageFont.truetype(r"C:\Windows\Fonts\tahomabd.ttf", 20)); S.append(im)
for p in range(0, 122, 32):
    q = S[p:p + 32]; o = Image.new("RGB", (8 * 216, 4 * 384))
    for j, im in enumerate(q): o.paste(im, (j % 8 * 216, j // 8 * 384))
    o.save(R + f"capcheck_{p // 32}.jpg", quality=88)
print(Image.open(R + "stills/1.jpg").size)
