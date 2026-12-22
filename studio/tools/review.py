import json, math, os
from PIL import Image, ImageDraw, ImageFont
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; cut = json.load(open(R + "source/cuts.json")); S = [math.ceil(c * 30 - 1e-3) for c in cut]; S[-1] = 4073; json.dump(S, open(R + "source/starts.json", "w"))
os.makedirs(R + "labels", exist_ok=True); F = lambda n: ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", n); T = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"
o = Image.new("RGB", (12 * 160, 11 * 300), "white"); d = ImageDraw.Draw(o)
for i in range(1, 123):
    im = Image.new("RGBA", (720, 1280), (0, 0, 0, 0)); q = ImageDraw.Draw(im); q.rounded_rectangle((20, 20, 250, 122), 16, fill=(0, 0, 0, 215)); q.text((135, 58), str(i), font=F(58), fill="#ffe14d", anchor="mm"); q.text((135, 102), f"{T(cut[i-1])} - {T(cut[i])}", font=F(22), fill="white", anchor="mm"); im.save(R + f"labels/{i:03d}.png")
    x, y = (i - 1) % 12 * 160, (i - 1) // 12 * 300; o.paste(Image.open(R + f"frames_full/{S[i-1] + int((S[i] - S[i-1]) * .6):04d}.jpg").resize((154, 274)), (x + 3, y + 24)); d.text((x + 6, y + 3), f"{i}", font=F(18), fill="black"); d.text((x + 154, y + 6), T(cut[i-1]), font=F(13), fill="#555", anchor="ra")
o.save(R + "bubble_boy_all_clips.jpg", quality=88)
