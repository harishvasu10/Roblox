"""sheet of the five times of day -> look/days.jpg and the page look/page9"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; O = R + "look/page9/"; os.makedirs(O, exist_ok=True)
F = lambda s: ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", s)
L = (("early", "Early morning"), ("noon", "Noon"), ("gold", "Late afternoon"), ("sunset", "Sunset"), ("snight", "Night")); P = []
for i, (d, n) in enumerate(L, 1):
    q = Image.open(R + f"film/day_{d}/{sys.argv[1] if len(sys.argv) > 1 else '01849'}.jpg").convert("RGB"); k = ImageDraw.Draw(q); t = f"{i}  {n}"; w = k.textlength(t, font=F(64)); k.rounded_rectangle((36, 36, 36 + w + 56, 146), 24, fill=(16, 18, 26)); k.text((64, 91), t, font=F(64), fill=(255, 255, 255), anchor="lm"); q.save(O + f"{i}_{d}.jpg", quality=88); P.append(q)
S = Image.new("RGB", (1642, 1168), (16, 18, 26))
for i, q in enumerate(P): S.paste(q.resize((324, 576), Image.LANCZOS), ((i % 5) * 329 + 1, 0))
S = S.crop((0, 0, 1642, 576)); S.save(O + "sheet.jpg", quality=90); S.save(R + "look/days.jpg", quality=90); print(os.listdir(O))
