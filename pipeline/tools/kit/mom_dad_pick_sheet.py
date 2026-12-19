"""Mom locked (floral blouse + ponytail hair) and dad tweed blazer in 3 subtle colours (Harish 04:59 IST)."""
from PIL import Image, ImageDraw, ImageFont
import json, os
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f = lambda s: ImageFont.truetype(F, s)
W = '/root/work/md'; out = '/mnt/project-files/main_character/family_v4_picks'; os.makedirs(out, exist_ok=True)
labels = dict(json.load(open(f'{W}/labels.json')))
for t in ['mom', 'dA', 'dB', 'dC']:
    c = Image.new('RGB', (1920, 1120), (238, 239, 243)); d = ImageDraw.Draw(c)
    for k, v in enumerate('fsb'):
        c.paste(Image.open(f'{W}/{t}_{v}.png').convert('RGB'), (k * 640, 80))
    d.text((24, 18), f'{labels[t]}  -  front / side / back', font=f(36), fill=(20, 20, 30))
    c.save(f'{out}/{t}_{labels[t].split(" - ", 1)[1].split(" (")[0].lower().replace(" + ", "_").replace(" ", "_")}.jpg', quality=90)
cw = 420
img = Image.new('RGB', (cw * 3 + 20, 130 + 720), (245, 245, 248)); d = ImageDraw.Draw(img)
d.text((20, 18), 'DAD - tweed blazer + first hairstyle - 3 subtle colours', font=f(40), fill=(20, 20, 30))
d.text((20, 74), 'Soft, not dark and not bright  |  real Roblox hair (black)  |  front + side', font=f(22), fill=(70, 70, 85))
for i, t in enumerate(['dA', 'dB', 'dC']):
    x = 10 + i * cw; y = 130
    d.rounded_rectangle((x + 4, y, x + cw - 4, y + 710), 14, fill=(255, 255, 255), outline=(205, 205, 215), width=2)
    d.text((x + 16, y + 12), f'{"ABC"[i]}  {labels[t].split(" - ", 1)[1]}', font=f(24), fill=(20, 20, 30))
    fr = Image.open(f'{W}/{t}_f.png').convert('RGB').crop((40, 40, 600, 1020)).resize((280, 490))
    img.paste(fr, (x + 6, y + 56))
    sd = Image.open(f'{W}/{t}_s.png').convert('RGB').crop((170, 40, 470, 1020)).resize((120, 392))
    img.paste(sd, (x + 290, y + 100))
img.save(f'{out}/00_dad_3_colours.jpg', quality=90); print('ok')
